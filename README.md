# PawPal+ - Pet Care Planner

## About

PawPal+ is my original project from Modules 1-3: an object-oriented pet-care tracker and daily planner. Owners can manage multiple pets and their one-time or recurring care tasks, mark tasks complete, filter and sort tasks, and generate a household schedule.

The original system's goal is to make everyday care easier to organize and review. Its deterministic scheduler considers task duration, due times, priorities, owner preferences, and one shared time budget, and explains tasks that do not fit.

## AI extension and reliability checks

When adding a care task, the owner can explicitly choose **Add task with Gemini category**. Gemini classifies the task description into a validated category and returns a short rationale. PawPal+ stores that category on the task; the scheduler uses owner category preferences when ordering otherwise comparable tasks. The owner can still add a task manually. Gemini only categorizes task text; it does not set medical urgency, make care decisions, or generate the schedule.

The deterministic scheduler validates every generated plan before returning it. It checks that each due task is either scheduled or has a skip reason, scheduled times do not overlap, and the plan respects the household time budget, deadlines, and end of day. `evaluate.py` checks the scheduler without API calls. `evaluate_ai.py` sends three fixed descriptions to Gemini twice each and checks expected categories and repeatability. These checks measure selected cases, not medical safety or universal model reliability.

## Architecture

The [Mermaid architecture diagram](diagrams/architecture.mmd) shows owner input flowing through the Streamlit app and Gemini categorization into the scheduler, validator, and output. The evaluation harnesses and automated tests exercise the same AI and scheduling components.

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

Install dependencies and create your local environment file:

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set your Gemini API key:

```text
GEMINI_API_KEY=your-key
```

`.env` is ignored by Git. Never commit or share the real key. `python-dotenv` loads this file; environment variables already set in the terminal take precedence. PawPal+ defaults to `gemini-3.5-flash-lite` for categorization. You can optionally set `GEMINI_MODEL` to override the default with a model enabled for your account.

Start the app:

```powershell
streamlit run app.py
```

Add a pet and care tasks in the browser. Choose **Add task manually** to use your category, or **Add task with Gemini category** to call Gemini and add the task with its validated category. The app displays the category in the task tables and the rationale in the add-task confirmation. Then click **Generate schedule**. App data is temporary and resets when the session ends.

Run the scheduler evaluation and unit tests:

```bash
python evaluate.py
python -m pytest
```

With `.env` configured, evaluate the actual Gemini categorizer (six model calls):

```bash
python evaluate_ai.py
```

This script exits unsuccessfully if the model returns an unexpected category or gives different categories for repeated inputs. API availability, model behavior, and usage limits may affect its results.

For a command-line example of task management and plan generation, run:

```bash
python main.py
```

## Sample interactions

An example AI-assisted task entry:

```text
Input: Take Buddy for a walk
Gemini category: exercise
Rationale: A walk is a physical activity.
Stored task category: exercise
```

Examples of the Gemini evaluation output (actual model results may vary):

```text
PASS | Give Buddy breakfast | expected: feeding; run 1: feeding; run 2: feeding; consistent: yes
PASS | Take Buddy for a walk | expected: exercise; run 1: exercise; run 2: exercise; consistent: yes
PASS | Brush Buddy's coat | expected: grooming; run 1: grooming; run 2: grooming; consistent: yes
Summary: 3/3 AI cases passed (100%).
```

The separate rule-based scheduler evaluation covers time-budget skips and deadlines. Its pass means the plan is internally consistent, not that every task fits or that care decisions are medically safe.

### Scheduler guardrail example

**Input:** 25 minutes available; a high-priority 20-minute walk and a medium-priority 10-minute breakfast, both due by 09:00.

**Behavior:** The scheduler places the walk at 08:00, skips breakfast because it would exceed the shared time budget, and checks that both tasks are accounted for.

**Result:** The app displays the skipped-task reason and warns that one due task could not be scheduled. Plan validation passes because the scheduled task meets constraints and the skipped task has an explanation; the warning tells the owner to review it.

If the plan is valid but some due tasks cannot be scheduled, the app shows a warning with the number of skipped tasks and their individual reasons. If no due tasks were skipped, it shows a success message.

## Design decisions

- Scheduling is deterministic and explainable: it uses due times, priority, owner preferences, and names.
- One shared time budget represents the owner's time across all pets.
- Reliability checks verify that tasks are accounted for and that scheduled times respect the budget, deadlines, and end of day. Failures are logged and raise an error.
- Gemini categories are suggestions, can be wrong, and should be reviewed. Only task descriptions are sent to Gemini; do not enter sensitive personal information.
- The project does not use Gemini output to make veterinary recommendations. The deterministic scheduler remains responsible for time, priority, preference, and deadline rules.

## Testing

Run `python evaluate.py` to check the deterministic scheduler. Run `python evaluate_ai.py` to query Gemini twice for each of three fixed task descriptions and compare the category labels. Run `python -m pytest` for offline unit tests; Gemini is mocked in tests, so no key or API calls are needed. The Streamlit app can also be smoke-tested with the command in [reproducible run evidence](evidence/run_evidence.md).

The evaluators and tests cover selected examples; they do not prove every classification or schedule is suitable. Model responses may vary, and no user study has tested whether the category labels or scheduling priorities match real owners' needs. Reliability checks do not assess medical safety.

## Reflection

I used AI assistance to brainstorm the design, implement and debug the scheduler and UI, add Gemini task categorization, and draft tests and documentation. The model suggestion changes the task category used by the existing scheduler, while plan validation remains deterministic. I added separate repeatability evaluation for both the scheduler and the AI categorizer.

I rejected using Gemini to recommend medical urgency or veterinary care because the project has no verified veterinary knowledge source. I would next improve overlapping-duration conflict detection and test categories and priorities with real owners. The current reliability checks only cover programmed scheduling constraints, not whether the care choices are medically appropriate.
