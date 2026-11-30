"""Evaluate Gemini task categorization for expected labels and repeatability."""

import logging
from collections.abc import Callable

from ai_assistant import AIServiceError, CategorySuggestion, suggest_task_category

CASES = (
    ("Give Buddy breakfast", "feeding"),
    ("Take Buddy for a walk", "exercise"),
    ("Brush Buddy's coat", "grooming"),
)


def run_ai_evaluation(
    categorize: Callable[[str], CategorySuggestion] = suggest_task_category,
) -> tuple[int, int]:
    """Run each fixed task through Gemini twice and compare the category results."""
    passed_count = 0

    for description, expected_category in CASES:
        try:
            first = categorize(description)
            second = categorize(description)
        except AIServiceError as error:
            print(f"FAIL | {description} | API/configuration error: {error}")
            continue

        consistent = first.category == second.category
        correct = first.category == expected_category and second.category == expected_category
        passed = consistent and correct
        status = "PASS" if passed else "FAIL"
        print(
            f"{status} | {description} | expected: {expected_category}; "
            f"run 1: {first.category}; run 2: {second.category}; "
            f"consistent: {'yes' if consistent else 'no'}"
        )
        passed_count += int(passed)

    total = len(CASES)
    score = passed_count / total * 100
    print(f"Summary: {passed_count}/{total} AI cases passed ({score:.0f}%).")
    return passed_count, total


if __name__ == "__main__":
    logging.basicConfig(level=logging.ERROR)
    passed, total = run_ai_evaluation()
    if passed != total:
        raise SystemExit(1)
