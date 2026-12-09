# Data & AI — Learning Log

**Updated:** 9 December 2026 | **Current:** Day 6 completed; Day 7 next.  
**Companion:** MASTER_ROADMAP.md

## Status key

- **Reviewed:** Submitted work was reviewed for the stated task; not necessarily executed independently by the tutor.
- **Practiced:** Evidence of practice exists, but mastery is not established.
- **Introduced:** Concept explained; independent performance not yet established.
- **Self-reported:** Learner reports completion; final code has not been reviewed.
- **Planned:** Not yet studied in this program.

## Session history

### Day 1 — 4 December 2026 | Python fundamentals
- **Work:** Lists, dictionary/order exercises, FizzBuzz, functions and discounts, sales cleaning and statistics.
- **Outcome:** Five exercises recorded as completed/reviewed in the previous session summary.
- **Strengths:** Mathematical reasoning, problem-solving, debugging.
- **Development:** Python syntax fluency, readability and interpreting requirements.
- **Git:** Commit/push assigned; completion not independently established for this day.
- **Next:** Loops, filtering and applied analysis.

### Day 2 — 5 December 2026 | Lists, loops and aggregation
- **Work:** Lists, loops, conditions, dictionaries, lists of dictionaries, filtering, aggregation and maximum-search logic; restaurant analyzer mini-project.
- **Outcome:** Earlier session review records four exercises and one mini-project completed, plus a reported GitHub commit/push.
- **Development:** f-string formatting, snake_case naming and avoiding unnecessary passes through data.
- **Next:** Dictionary-based business analysis.

### Day 3 — 6 December 2026 | Dictionaries and business analysis
- **Work:** Dictionary values and keys, excluding a category/day from calculations, averages, maximum/minimum and identifying the corresponding key; dictionary methods and f-strings.
- **Outcome:** Highest-sales-day exercise reviewed; prior session records completion of the day's study.
- **Development:** Requirement reading, method fluency, reusable code and concise expressions. Avoid repeating already-demonstrated basic aggregation.
- **Next:** Nested dictionaries, functions and more complex datasets.

### Day 4 — 7 December 2026 | Reusable analysis and CSV
- **Work:** Functions, type conversion, nested dictionaries, dynamic aggregation, CSV reading/writing and a basic ETL pipeline; department report export.
- **Outcome:** Earlier session summary records a reviewed department report and completed study session. GitHub commit suggested; completion not established.
- **Development:** Dynamic group aggregation, nested data structures, keys versus values.
- **Next:** Dirty data, exception handling and preserving raw data.

### Day 5 — 8 December 2026 | Advanced cleaning and reporting

| Exercise | Outcome | Evidence / notes |
|---|---|---|
| 1. Employee filtering and aggregation | Reviewed | IT employees: Adam, Omar, David. IT average 4700; highest David 5100; overall average 4066.67; difference 633.33. Wrong variable in average expression corrected. |
| 2. Basic cleaning | Reviewed | Whitespace removal, name casing, uppercase departments, integer salaries, removal of missing salaries; five valid records. Original dictionaries were modified; duplicate appending issue corrected. |
| 3. Advanced cleaning | Reviewed | `try/except`, `continue`, integer conversion, positive-salary filtering, individual dictionary copies. Five valid, four rejected; original dataset remained unchanged in submitted output. Zero salary was a stated rule but no zero-valued test record was provided. |
| 4. Employee data pipeline | Self-reported complete | Initial record counts reviewed (9 total, 5 valid, 4 rejected). Final `generate_report()` code not submitted/reviewed. Department aggregation and final return structure remain unverified. |

**New concepts:** Exception handling (`ValueError`, `TypeError`), `continue` in nested loops, shallow copies, object references, and tuple unpacking / returning dictionaries.

**Specific learning points:**
- Changing a dictionary value does not update a previously bound local variable holding the old string.
- A list's `.copy()` does not copy its contained dictionaries; copying each flat employee dictionary protects the raw records in this exercise.
- `continue` skips the nearest enclosing loop. Catching exceptions too broadly can hide logic errors.
- A report receiving only cleaned records cannot infer how many original records were rejected. Pass both datasets/counts, clean once inside the report, or return rejected records from cleaning.
- Returning several values in a tuple or dictionary was explained; independent final implementation has not been reviewed.

**Strengths observed:** Debugged duplicates and variable selection; identified a genuine function-design flaw in the reporting exercise; applied a dictionary-copy correction.

**Needs reinforcement:** References and mutation, dynamic grouping, clean function contracts, focused exception handling, separating cleaning from reporting where useful, and avoiding duplicate calls. Reinforce through future work rather than reassigning basic exercises.

**Reference results for unverified final report:** Total salaries 20200; average 4040.00; highest David 5100; IT average 4650.00, HR average 3200.00, FINANCE average 4500.00. These are expected results, not a claim about the final code.

**Tutor process issues to avoid:** Repeated basic function material despite prior practice; initially specified a report signature that lacked data needed for rejected counts; did not clearly distinguish a list copy from per-record copies; final mini-project completion was reported without final code review. Verify exercises and preserve review distinctions in future.

**Git:** End-of-day commit suggested; not verified.

## Current competency snapshot

| Skill | Status | Next action |
|---|---|---|
| Python variables, conditions, loops, lists | Practiced/reviewed | Use in real tasks; no routine repetition |
| Dictionaries and nested records | Practiced/reviewed | Apply to dynamic aggregation |
| Functions and parameters | Practiced/reviewed | Improve design and reuse |
| Filtering, sums, averages, maximums | Practiced/reviewed | Use Pandas equivalents next |
| CSV reading/writing | Previously reviewed in Day 4 summary | Build on it with Pandas |
| String cleaning and type conversion | Reviewed | Apply to tabular data |
| Exception handling and `continue` | Reviewed on assigned dataset | Handle errors narrowly and intentionally |
| Shallow copies and object references | Practiced/reviewed | Reinforce as needed in context |
| Multiple return values / tuple unpacking | Introduced | Apply in a future independently reviewed exercise |
| Dynamic department aggregation | Prior practice; Day 5 final implementation unverified | Review in future group-by task |
| Git/GitHub | Practiced; Day 2 completion previously reported | Commit meaningful changes regularly |
| SQL | Prior learning; current fluency not reassessed | Benchmark later; avoid needless repetition |
| Pandas fundamentals | Practiced/reviewed | Missing-data handling and cleaning next |
| NumPy, visualization | Planned | Introduce progressively |
| BI, APIs, pipelines at scale, cloud, LLMs, AI agents | Planned; basic pipeline concepts already practiced | Follow roadmap and adjust with progress |

## Day 6 — 8–9 December 2026 | Pandas fundamentals

- Exercise 1: DataFrame construction, shape, columns and dtypes reviewed; table print present in code.
- Exercise 2: CSV loading, head/tail, shape, info and missing counts reviewed across submissions. Fixed empty CSV and unnecessary print(info()); correctly answered Boolean sum example (2).
- Exercise 3: All three filters reviewed (6, 3, 2 rows); combined conditions correct. Separate variables requested but not used.
- Exercise 4: Vectorized shipping cost and column selection reviewed; all values correct, including NaN; column spelling corrected in later submission.
- Exercise 5: All six metrics reviewed (142.90, 20.41, 10.75, 34.00, 7, 2.5); describe output and average formatting corrected.
- Exercise 6: Solar mini-project core logic reviewed. Total 355 kWh, mean 50.71 kWh, mean site yield 3.59 kWh/kW; Berlin, Hamburg, Munich, Dresden qualify. Initially omitted active-status condition and used isna().count(); both corrected in final visible code. Missing-count output not visible in final screenshot. Dimensions not demonstrated; redundant full filtered table, units and two-decimal formatting remain incomplete. Session closed without further repetition.
- Strengths: Boolean indexing, vectorization, numerical accuracy, independent application to new dataset.
- Reinforce in context: return versus display, count versus sum, business requirement completeness, naming and report formatting. Missing-data handling not yet taught.
- Git: VS Code history shows Day 6 local commits; final revision commit and remote push not verified.
- Evidence: screenshot review, not independent execution of learner code. Day 5 final report remains unverified.

## Day 7 — Next session

Pandas cleaning: missing-data policies, nullable types, duplicates, string normalization and validation. Use a new realistic dataset; avoid repeating manual Python cleaning or basic inspection. Assign one verified exercise at a time.

## Template for future sessions

### Day N — YYYY-MM-DD | Topic
- Previous progress reviewed:
- New concepts introduced:
- Exercises and review status:
- Applied challenge and outcome:
- Correctness/readability/efficiency feedback:
- Difficulties and corrections:
- Git/portfolio evidence:
- Next objective:
- Unverified items / tutor errors:

## Evidence limitations

Days 1–4 are reconstructed from available earlier session summaries and conversation excerpts; original code for every exercise was not re-examined for this log. Day 5 is based on the current conversation and its reported screenshot reviews, not independent execution of the learner's entire code. No skill is marked permanently mastered here. Update entries with original submissions or explicit verification when available.
