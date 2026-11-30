# PawPal+ Project Reflection

## 1. System Design

**a. Initial design**

- My first diagram had four classes: Owner, Pet, Task, and Scheduler. Owner keeps the pets, each pet keeps its tasks, and Scheduler makes a daily plan.

**b. Design changes**

I added methods for filtering and sorting tasks, checking time conflicts, and creating the next occurrence of a recurring task. I also made the available time one shared limit for all the owner's pets.

---

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

- The scheduler checks due times, priority, owner preferences, and the owner's available minutes. Tasks that do not fit are listed as skipped.
- I put due times and high priority tasks first because they are the most important to finish on time.

**b. Tradeoffs**

The conflict check only reports tasks with the exact same scheduled start time. It does not check whether tasks with different start times overlap because of their durations. This keeps the check simple. A future version could check for overlapping time ranges.

The check groups tasks by start time in one pass instead of comparing every pair. This is easier to read and works efficiently for a small schedule.

---

## 3. AI Collaboration

**a. How you used AI**

- I used an AI coding assistant to brainstorm the UML, implement and debug the scheduler and Streamlit UI, add tests, and update documentation.
- Asking it to explain a specific behavior and then verify it with tests was most helpful.

**b. Judgment and verification**

- I accepted the suggestion to add a bounded Gemini feature: classify task descriptions into a fixed set of categories, then pass the validated category into the existing scheduler. I also kept plan validation in the scheduling workflow.
- I rejected asking Gemini to set medical urgency or give veterinary advice because the project has no verified veterinary knowledge source.
- The AI evaluation repeats each of three fixed descriptions and checks both the expected label and consistency. Unit tests mock Gemini so they run without an API key; the live evaluation requires a configured key and uses the default model.

---

## 4. Testing and Verification

**a. What you tested**

- I tested adding pets and tasks, completion, recurring tasks, sorting, filtering, schedule limits, due times, and conflict warnings.
- These tests help catch mistakes in the main behaviors.

**b. Confidence**

- Unit tests cover local parsing, API configuration handling, and repeatability evaluation logic. Live model consistency must be checked with `python evaluate_ai.py`.
- These checks cover selected labels and programmed scheduling rules, not medical appropriateness or every possible schedule.

---

## 5. Reflection

**a. What went well**

- I am most satisfied that the scheduler works for more than one pet and explains tasks it could not schedule.

**b. What you would improve**

- I would improve conflict detection so it checks overlapping durations, not just exact start times, and evaluate Gemini's categorization on a larger set of real owner-written tasks.

**c. Key takeaway**

- Separate chat sessions for the diagram, implementation, tests, and UI helped me focus on one phase at a time.
- I learned that I need to guide and check the AI's work. I am still responsible for deciding what fits my design and testing that it works.
