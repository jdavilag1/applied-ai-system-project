# PawPal+ Model Card

## System overview

PawPal+ is a deterministic pet-care planning application, not a generative AI model. It organizes user-entered tasks into a daily schedule using due times, priority, owner preferences, and one shared time budget. Reliability checks verify schedule structure and constraints; they do not determine whether a task is medically appropriate.

## Limitations and biases

- The planner relies on the owner entering accurate tasks, durations, deadlines, preferences, and available time. Missing or incorrect information can produce an unsuitable schedule.
- Its fixed ordering rules can favor tasks with earlier deadlines and higher configured priority. The rules do not understand medical urgency, species-specific needs, age, or context unless the owner represents those needs in the task data.
- Pets and tasks are handled through the same general scheduling rules. The system does not know whether delaying a particular medication or care activity is safe.
- A passed reliability check means tasks are accounted for and the schedule fits programmed constraints; it does not mean the care plan is complete, optimal, or safe.
- The project has automated tests for selected cases, but no broad real-world or veterinary evaluation. Its conflict-warning helper only detects tasks with identical start times.

## Potential misuse and safeguards

Someone could treat the generated schedule as veterinary advice, use it to justify delaying important care, or rely on it despite entering inaccurate information. The app should be used only as an organizational aid. Owners should review skipped tasks and the schedule, and ask a veterinarian about medical priorities or care decisions.

The current safeguards are limited: the planner reports why due tasks were skipped, checks generated schedules against explicit time and deadline rules, and logs plan outcomes and validation failures. These checks do not assess medical risk, and the app does not currently enforce veterinary review or prevent unsafe task priorities. A human must remain responsible for care decisions.

## Reliability testing and observations

The latest automated test run passed **13 out of 13 tests**. Tests cover task completion and recurrence, pet/task ownership, sorting and filtering, shared time limits, deadlines, conflict warnings, and reliability validation. The app was also smoke-tested, and the command-line demo ran.

One useful distinction from testing was that a task being skipped does not necessarily mean the planner failed: if the task is recorded with a clear reason, the plan can pass its accounting check. Conversely, these checks can pass while the real-world care choices are still inappropriate. That is why a passing result must not be presented as a guarantee of safe care.

## Human review

No formal peer or user evaluation has been conducted. In normal use, the pet owner is expected to review the generated schedule and any skipped-task explanations before relying on it. This is a recommended human check, not a measured evaluation result.

## Collaboration with AI

I used AI assistance to compare possible project features and to help implement and document reliability checks in the existing scheduler. I accepted the suggestion to put validation in the main planning flow and show its result in the app, rather than making it a standalone test script, because that changes and checks the actual schedule users see.

I did not describe the result as an AI-generated or medically intelligent schedule. I kept it explicitly described as deterministic rule-based planning because the project has no language model, retrieval system, or veterinary knowledge source. That wording is more accurate and avoids implying capabilities the software does not have.
