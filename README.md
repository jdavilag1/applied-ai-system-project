# PawPal+ - Pet Care Planner

## About

PawPal+ is my project from Modules 1-3. It helps pet owners track care tasks and plan their day across multiple pets. The scheduler considers task duration, due times, priorities, owner preferences, and one shared time budget, and explains tasks that do not fit.

PawPal+ uses clear, rule-based scheduling rather than a generative AI model. Its goal is to make everyday care easier to organize and review.

## Architecture

The [system diagram](diagrams/architecture.mmd) shows owner input flowing through the Streamlit app to the scheduler and reliability checks. The app displays the schedule and skipped-task reasons; logging records outcomes, and automated tests check core behavior.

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

Add pets and care tasks in the browser, then click **Generate schedule**. Review the plan, reliability result, and any skipped-task reasons. To run the demo or tests instead, use `python main.py` or `python -m pytest`. App data is temporary and resets when the session ends.

## Sample interactions

Examples assume the schedule starts at 08:00.

**Tasks fit:** With 45 available minutes, a 5-minute medication due at 08:15, a 25-minute walk due at 09:00, and 10-minute feeding task, the app schedules them at 08:00, 08:05, and 08:30. It reports that reliability checks passed.

**A task does not fit:** With 30 available minutes, a 20-minute walk and 15-minute grooming task, the app schedules the walk and reports:

```text
Not scheduled:
- Grooming: Exceeds the owner's remaining daily time.
Reliability checks passed
```

The check passes because every due task is scheduled or has a skip reason; it does not mean every task fits.

## Design decisions

- Scheduling is deterministic and explainable: it uses due times, priority, owner preferences, and names.
- One shared time budget represents the owner's time across all pets.
- Reliability checks verify that tasks are accounted for and that scheduled times respect the budget, deadlines, and end of day. Failures are logged and raise an error.
- The project uses Streamlit and Python without an external model or API. This keeps setup simple, but the app does not learn preferences or give veterinary advice.

## Testing

The latest `python -m pytest` run passed **13/13 tests**. Tests cover task completion and recurrence, ownership, sorting and filtering, time limits, deadlines, conflicts, and reliability checks. I also smoke-tested the Streamlit app and ran the command-line demo.

The tests show the planner behaves as expected in the cases covered; they do not prove every schedule is suitable. No user study has tested whether its priorities match real owners' needs. Reliability checks also do not assess medical safety.

## Reflection

I learned to break a planning problem into explicit rules and test not only scheduled tasks, but also what gets skipped and why. Clear checks make the system easier to trust, while being honest about its limits is just as important.
