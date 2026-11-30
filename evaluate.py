"""Run deterministic end-to-end checks against representative scheduling inputs."""

import logging
from datetime import date, time

from diagrams.pawpal_system import Owner, Pet, Scheduler, Task


EVALUATION_DATE = date(2026, 1, 15)


def _format_result(
    plan: list[tuple[Pet, Task]],
    skipped: list[tuple[str, str]],
) -> str:
    scheduled = [
        (
            task.description,
            task.scheduled_time.strftime("%H:%M") if task.scheduled_time else None,
        )
        for _, task in plan
    ]
    return f"scheduled: {scheduled}; skipped: {skipped}"


def _evaluate_preference_order() -> tuple[bool, str]:
    pet = Pet("Mochi", "dog")
    pet.add_task(Task("Morning walk", 20, priority="medium", category="exercise"))
    pet.add_task(Task("Breakfast", 10, priority="medium", category="feeding"))
    owner = Owner("Jordan", 40, preferences=["feeding"], pets=[pet])
    scheduler = Scheduler(start_time=time(8, 0))

    plan = scheduler.generate_daily_plan(owner, EVALUATION_DATE)
    scheduled = [
        (task.description, task.scheduled_time.strftime("%H:%M"))
        for _, task in plan
        if task.scheduled_time is not None
    ]
    skipped = [(task.description, reason) for _, task, reason in scheduler.unscheduled_tasks]
    passed = (
        scheduled == [("Breakfast", "08:00"), ("Morning walk", "08:10")]
        and not skipped
        and not scheduler.validate_daily_plan(owner, plan, EVALUATION_DATE)
    )
    return passed, _format_result(plan, skipped)


def _evaluate_time_budget_guardrail() -> tuple[bool, str]:
    pet = Pet("Mochi", "dog")
    pet.add_task(Task("Walk", 20, priority="high"))
    pet.add_task(Task("Breakfast", 10, priority="medium"))
    owner = Owner("Jordan", 25, pets=[pet])
    scheduler = Scheduler(start_time=time(8, 0))

    plan = scheduler.generate_daily_plan(owner, EVALUATION_DATE)
    skipped = [(task.description, reason) for _, task, reason in scheduler.unscheduled_tasks]
    passed = (
        [
            (task.description, task.scheduled_time.strftime("%H:%M"))
            for _, task in plan
            if task.scheduled_time is not None
        ]
        == [("Walk", "08:00")]
        and skipped == [("Breakfast", "Exceeds the owner's remaining daily time.")]
        and not scheduler.validate_daily_plan(owner, plan, EVALUATION_DATE)
    )
    return passed, _format_result(plan, skipped)


def _evaluate_deadline_guardrail() -> tuple[bool, str]:
    pet = Pet("Biscuit", "cat")
    pet.add_task(Task("Medication", 15, priority="high", due_time=time(8, 10)))
    pet.add_task(Task("Breakfast", 10, priority="high", due_time=time(9, 0)))
    owner = Owner("Jordan", 60, pets=[pet])
    scheduler = Scheduler(start_time=time(8, 0))

    plan = scheduler.generate_daily_plan(owner, EVALUATION_DATE)
    skipped = [(task.description, reason) for _, task, reason in scheduler.unscheduled_tasks]
    passed = (
        [
            (task.description, task.scheduled_time.strftime("%H:%M"))
            for _, task in plan
            if task.scheduled_time is not None
        ]
        == [("Breakfast", "08:00")]
        and skipped == [("Medication", "Cannot finish by its due time (08:10).")]
        and not scheduler.validate_daily_plan(owner, plan, EVALUATION_DATE)
    )
    return passed, _format_result(plan, skipped)


def run_evaluations() -> tuple[int, int]:
    """Run predefined scenarios and return the pass count and total."""
    scenarios = [
        ("owner preference ordering", _evaluate_preference_order),
        ("shared time-budget guardrail", _evaluate_time_budget_guardrail),
        ("deadline guardrail", _evaluate_deadline_guardrail),
    ]
    passed_count = 0

    for name, evaluate in scenarios:
        first_result = evaluate()
        second_result = evaluate()
        repeatable = first_result == second_result
        passed = first_result[0] and second_result[0] and repeatable
        result = "PASS" if passed else "FAIL"
        print(
            f"{result} | {name} | {first_result[1]} | "
            f"repeatable: {'yes' if repeatable else 'no'}"
        )
        passed_count += int(passed)

    total = len(scenarios)
    score = passed_count / total * 100
    print(f"Summary: {passed_count}/{total} scenarios passed ({score:.0f}%).")
    return passed_count, total


if __name__ == "__main__":
    logging.basicConfig(level=logging.ERROR)
    passed, total = run_evaluations()
    if passed != total:
        raise SystemExit(1)
