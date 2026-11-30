# PawPal+ Reproducible Run Evidence

Run these commands from the repository root after installing dependencies with `python -m pip install -r requirements.txt`.

## End-to-end evaluation

**Command:** `python evaluate.py`

**Output:**

```text
PASS | owner preference ordering | scheduled: Breakfast, Morning walk
PASS | shared time-budget guardrail | skipped: [('Breakfast', "Exceeds the owner's remaining daily time.")]
PASS | deadline guardrail | scheduled: Breakfast; skipped: [('Medication', 'Cannot finish by its due time (08:10).')]
Summary: 3/3 scenarios passed (100%).
```

The script runs the real scheduler on three fixed inputs and checks the resulting schedule, skip explanation, and reliability validation. It exits unsuccessfully if any scenario fails.

## Automated tests

**Command:** `python -m pytest`

**Output:**

```text
============================= test session starts =============================
collected 14 items

tests\test_pawpal_system.py ..............                               [100%]

============================== 14 passed in 0.05s ==============================
```

The tests cover task completion and recurrence, owner/pet/task relationships, sorting and filtering, shared time limits, deadlines, conflicts, and reliability validation.

## Command-line demo

**Command:** `python main.py`

**Output:**

```text
Tasks Sorted by Due Time
07:30 - Breakfast
08:15 - Give medication
09:00 - Morning walk

Pending Tasks for Mochi
- Mochi: Morning walk
- Mochi: Breakfast

Completed Breakfast; next daily occurrence is due after 2026-11-28.

Conflict Check
Warning: 08:00 conflict: Morning walk for Mochi, Give medication for Biscuit are scheduled at the same time.

Today's Schedule
08:00 - Give medication for Biscuit (5 min, high priority)
08:05 - Morning walk for Mochi (25 min, high priority)
```

## Streamlit startup smoke test

**Command:**

```powershell
python -c "from streamlit.testing.v1 import AppTest; app = AppTest.from_file('app.py').run(); assert not app.exception, app.exception; print('PASS: Streamlit app rendered without exceptions.')"
```

**Output:**

```text
PASS: Streamlit app rendered without exceptions.
```

To launch the interactive browser UI rather than the smoke test, run `streamlit run app.py`.
