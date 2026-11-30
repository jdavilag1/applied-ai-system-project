import json
import os
from unittest.mock import patch

import pytest

from ai_assistant import (
    AIServiceError,
    CategorySuggestion,
    _parse_category_response,
    suggest_task_category,
)
from evaluate_ai import CASES, run_ai_evaluation


def test_category_response_is_parsed_and_validated() -> None:
    suggestion = _parse_category_response(
        json.dumps({"category": "feeding", "rationale": "The task is meal-related."})
    )

    assert suggestion == CategorySuggestion(
        category="feeding",
        rationale="The task is meal-related.",
    )


def test_category_response_rejects_unsupported_category() -> None:
    with pytest.raises(AIServiceError, match="outside the supported format"):
        _parse_category_response(
            json.dumps({"category": "veterinary advice", "rationale": "Not allowed."})
        )


def test_gemini_suggestion_uses_structured_output_without_storing_interaction() -> None:
    response_text = json.dumps(
        {"category": "exercise", "rationale": "A walk is an exercise task."}
    )
    with patch.dict(
        os.environ,
        {"GEMINI_API_KEY": "test-key"},
    ):
        with patch("ai_assistant.genai.Client") as client_factory:
            client = client_factory.return_value
            client.interactions.create.return_value.output_text = response_text

            suggestion = suggest_task_category("  Take Buddy for a walk  ")

    assert suggestion.category == "exercise"
    client_factory.assert_called_once_with(api_key="test-key")
    request = client.interactions.create.call_args.kwargs
    assert request["model"] == "gemini-3.5-flash-lite"
    assert request["input"] == "Task description: Take Buddy for a walk"
    assert request["response_format"]["mime_type"] == "application/json"
    assert request["store"] is False


def test_gemini_suggestion_requires_environment_configuration() -> None:
    with patch.dict(os.environ, {"GEMINI_API_KEY": ""}):
        with pytest.raises(AIServiceError, match="Set GEMINI_API_KEY"):
            suggest_task_category("Give Buddy breakfast")


def test_ai_evaluator_repeats_each_input_and_checks_expected_labels() -> None:
    calls: list[str] = []
    expected_by_description = dict(CASES)

    def categorize(description: str) -> CategorySuggestion:
        calls.append(description)
        return CategorySuggestion(expected_by_description[description], "Test rationale.")

    assert run_ai_evaluation(categorize) == (3, 3)
    assert calls == [description for description, _ in CASES for _ in range(2)]


def test_ai_evaluator_fails_when_repeated_category_changes(capsys) -> None:
    first_description = CASES[0][0]
    call_counts: dict[str, int] = {}
    expected_by_description = dict(CASES)

    def categorize(description: str) -> CategorySuggestion:
        call_counts[description] = call_counts.get(description, 0) + 1
        category = expected_by_description[description]
        if description == first_description and call_counts[description] == 2:
            category = "general"
        return CategorySuggestion(category, "Test rationale.")

    assert run_ai_evaluation(categorize) == (2, 3)
    assert "consistent: no" in capsys.readouterr().out
