# PawPal+ Model Card

## System overview

PawPal+ combines Gemini-backed task categorization with a deterministic pet-care scheduler. When the owner explicitly requests AI categorization, Gemini classifies only the task description into a fixed set of categories and returns a short rationale. The chosen category is stored on the task and can affect preference-based ordering. The owner can also add tasks manually. The deterministic scheduler uses due times, priority, owner preferences, and one shared time budget; reliability checks verify programmed constraints, not medical appropriateness.

## Limitations and biases

- The planner relies on the owner entering accurate tasks, durations, deadlines, preferences, and available time. Missing or incorrect information can produce an unsuitable schedule.
- Gemini can misclassify ambiguous or unusual task descriptions. Its category is organizational, not a recommendation about what care is needed or how urgent it is.
- Task descriptions submitted for AI categorization are sent to Google's Gemini API. API access requires a valid key, an available Gemini model, and internet access, and may be subject to usage limits or charges.
- Its fixed ordering rules can favor tasks with earlier deadlines and higher configured priority. The rules do not understand medical urgency, species-specific needs, age, or context unless the owner represents those needs in the task data.
- Pets and tasks are handled through the same general scheduling rules. The system does not know whether delaying a particular medication or care activity is safe.
- A passed reliability check means tasks are accounted for and the schedule fits programmed constraints; it does not mean the care plan is complete, optimal, or safe.
- The project has automated tests for selected cases, but no broad real-world or veterinary evaluation. Its conflict-warning helper only detects tasks with identical start times.

## Potential misuse and safeguards

Someone could treat the generated schedule as veterinary advice, use it to justify delaying important care, or rely on it despite entering inaccurate information. The app should be used only as an organizational aid. Owners should review skipped tasks and the schedule, and ask a veterinarian about medical priorities or care decisions.

The safeguards constrain Gemini's response to a JSON schema and an allowlist of categories, validate the result before adding the task, and show its rationale. The planner reports why due tasks were skipped, checks generated schedules against explicit time and deadline rules, and logs API and plan validation failures without logging the task description or key. These checks do not assess medical risk or guarantee classification quality. A human must review AI-generated categories and remain responsible for care decisions.

## Reliability testing and observations

The offline tests cover task completion and recurrence, pet/task ownership, sorting and filtering, shared time limits, deadlines, conflict warnings, reliability validation, response parsing, configuration errors, and the AI evaluation harness. The separate `evaluate_ai.py` script makes six live API calls to test three categories twice each; results depend on model availability and responses.

One useful distinction from testing was that a task being skipped does not necessarily mean the planner failed: if the task is recorded with a clear reason, the plan can pass its accounting check. Conversely, these checks can pass while the real-world care choices are still inappropriate. That is why a passing result must not be presented as a guarantee of safe care.

## Human review

No formal peer or user evaluation has been conducted. In normal use, the pet owner is expected to review the generated schedule and any skipped-task explanations before relying on it. This is a recommended human check, not a measured evaluation result.

## Collaboration with AI

I used AI assistance to compare possible project features and to help implement the Gemini category suggestion flow, reliability checks, and evaluation scripts. I accepted the suggestion to keep scheduling deterministic while using Gemini for a bounded, structured classification that influences task categories.

I rejected using Gemini to infer medical urgency or generate veterinary advice because the project has no verified veterinary knowledge source. Gemini categorizes tasks; it does not generate or medically validate the schedule. That distinction avoids implying capabilities the software does not have.
