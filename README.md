# PawPal+ - Pet Care Planner

## About

PawPal+ is my original project from Modules 1-3: an object-oriented pet-care tracker and daily planner. Owners can manage multiple pets and their one-time or recurring care tasks, mark tasks complete, filter and sort tasks, and generate a household schedule.

The original system's goal is to make everyday care easier to organize and review. Its deterministic scheduler considers task duration, due times, priorities, owner preferences, and one shared time budget, and explains tasks that do not fit.

## Extension: integrated reliability checks

The scheduler validates every generated plan before returning it. It checks that each due task is either scheduled or has a skip reason, scheduled times do not overlap, and the plan respects the household time budget, deadlines, and end of day. The Streamlit UI reports the validation result, while `evaluate.py` runs each of three fixed scenarios twice and compares the full scheduled-task times and skip reasons. These checks test consistency of this deterministic scheduler, not a generative AI model, and do not assess veterinary safety.

## Architecture

The system diagram shows owner input flowing through the Streamlit app to the scheduler and reliability checks. The UI displays the schedule and skipped-task reasons; the evaluation harness and automated tests exercise the same scheduling core.

## Setup

Requires Python 3.10 or newer. From the project folder:

```bash
python -m venv .venv
```

Activate the environment:

```powershell
# Windows
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS/Linux
source .venv/bin/activate
```

Install dependencies and start the app:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Add pets and care tasks in the browser, then click Generate schedule. Review the plan, reliability result, and any skipped-task reasons. App data is temporary and resets when the session ends.

Run the end-to-end evaluation and unit tests from the project folder:

```bash
python evaluate.py
python -m pytest
```

For a command-line example of task management and plan generation, run:

```bash
python main.py
```

## Sample interactions

Examples assume the schedule starts at 08:00. The evaluation harness uses a fixed date and prints:

```text
PASS | owner preference ordering | scheduled: [('Breakfast', '08:00'), ('Morning walk', '08:10')]; skipped: [] | repeatable: yes
PASS | shared time-budget guardrail | scheduled: [('Walk', '08:00')]; skipped: [('Breakfast', "Exceeds the owner's remaining daily time.")] | repeatable: yes
PASS | deadline guardrail | scheduled: [('Breakfast', '08:00')]; skipped: [('Medication', 'Cannot finish by its due time (08:10).')] | repeatable: yes
Summary: 3/3 scenarios passed (100%).
```

**Input:** 25 minutes available; a high-priority 20-minute walk and a 10-minute breakfast.

**Behavior:** The scheduler schedules the walk, skips breakfast, and runs its plan-accounting checks.

**Result:** `Breakfast` is reported as exceeding the remaining daily time; the plan passes validation because both due tasks are accounted for.

**Input:** Medication takes 15 minutes and is due by 08:10; breakfast takes 10 minutes and is due by 09:00.

**Behavior:** The scheduler will not place a task that cannot finish by its deadline, but continues considering later tasks.

**Result:** Medication is skipped with `Cannot finish by its due time (08:10).`; breakfast is scheduled at 08:00, and the reliability checks pass.

If the plan is valid but some due tasks cannot be scheduled, the app shows a warning with the number of skipped tasks and their individual reasons. If no due tasks were skipped, it shows a success message. Validation verifies accounting and scheduling constraints, not whether care decisions are medically appropriate.

## Design decisions

- Scheduling is deterministic and explainable: it uses due times, priority, owner preferences, and names.
- One shared time budget represents the owner's time across all pets.
- Reliability checks verify that tasks are accounted for and that scheduled times respect the budget, deadlines, and end of day. Failures are logged and raise an error.
- The project uses Streamlit and Python without an external model or API. This keeps setup simple, but the app does not learn preferences or give veterinary advice.

## Testing

Run `python evaluate.py` to check three predefined end-to-end inputs twice each, compare their complete results for consistency, and print a pass/fail score. Run `python -m pytest` for unit tests covering task completion and recurrence, ownership, sorting and filtering, time limits, deadlines, conflicts, reliability checks, and the evaluation harness. The Streamlit app can also be smoke-tested with the command in [reproducible run evidence](evidence/run_evidence.md).

The evaluator and tests show the planner behaves as expected in the cases covered; they do not prove every schedule is suitable. No user study has tested whether its priorities match real owners' needs. Reliability checks also do not assess medical safety.

## Reflection

I used AI assistance to brainstorm the design, implement and debug the scheduler and UI, and draft tests and documentation. I accepted the suggestion to validate plans inside the scheduling workflow so the same checks protect both the app and command-line use. I also added a repeatable evaluation command rather than relying only on hand-picked screenshots.

I rejected expanding the planner into a generative or veterinary-advice system: it has no verified veterinary knowledge source, and deterministic rules are easier to inspect for this project's purpose. I would next improve overlapping-duration conflict detection and test priorities with real owners. The current reliability checks only cover programmed scheduling constraints, not whether the care choices are medically appropriate.
