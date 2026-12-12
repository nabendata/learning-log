# Data & AI — Learning Log

**Updated:** 12 December 2026 | **Current:** Day 9 completed and reviewed; Day 10 next.  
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

### Day 6 — 8–9 December 2026 | Pandas foundations
- **Work:** DataFrame/Series, inspection, Boolean filtering, vectorization and descriptive statistics, as recorded in the recent session recap.
- **Evidence:** GitHub commits [day6 pandas](https://github.com/nabendata/learning-log/commit/777f2524aa3c8ced78782789b96ba744a04b909e) and [day 6 3rd commit](https://github.com/nabendata/learning-log/commit/ed16f6ccd3769d59f456c95a8c708281e2e090f3). Source files not re-reviewed in this update.
- **Outcome:** Prior session recorded complete; practiced, not independently reverified.

### Day 7 — 9–10 December 2026 | Pandas cleaning and ETL
- **Work:** DataFrame cleaning and e-commerce ETL according to the recent recap.
- **Evidence:** [Cleaning commit](https://github.com/nabendata/learning-log/commit/5077bdd6defad2947e8e600eb60746591533ab3a) and [Day 7–8 mini-project](https://github.com/nabendata/learning-log/commit/01215b3b07baf8b860c9650eabe01db93d90d82c).
- **Outcome:** Prior session recorded complete; source files not re-reviewed here.

### Day 8 — 10–11 December 2026 | Grouping and aggregation
- **Work:** `groupby()`, `agg()`, sorting and `transform()` according to prior recap; groupby and aggregation also demonstrated in Day 9 submissions.
- **Evidence:** [Groupby exercises](https://github.com/nabendata/learning-log/commit/e6c31e5e6ac98328873b8390234755917f944458), [additional exercises](https://github.com/nabendata/learning-log/commit/ec530b453685307b336e6751d2c7a8f3dab26436).
- **Outcome:** Prior session recorded complete. Earlier source files not re-reviewed; grouping and aggregation reviewed in Day 9.

### Day 9 — 12 December 2026 | Joins, reconciliation and multi-table reporting

| Exercise | Outcome | Evidence / notes |
|---|---|---|
| 1. Inner and left joins | Reviewed | Inner 4 rows, left 5; order 105 unmatched. Boolean filtering completed after syntax reminder. |
| 2. Duplicate keys | Reviewed | Revenue inflated from 500 to 850; learner replaced manual deletion with `drop_duplicates()` and restored 500. |
| 3. Merge validation | Reviewed | Used `validate="m:1"`; duplicate keys raised MergeError, cleaned table passed. |
| 4. Outer join and reconciliation | Reviewed | `left_on`, `right_on`, `indicator=True`, `validate="m:1"`; 3 both, 1 left_only (employee 104 / OPS), 1 right_only (MKT / budget 60000). Used `groupby().size()` independently. |
| 5. E-commerce profitability pipeline | Reviewed | Cleaned customer duplicates, merged three tables with validation, separated invalid orders 107 and 108, calculated revenue/profit by vectorization, grouped and sorted regional report, corrected CSV export. |

**Final report verified against committed CSV:**

| Region | Orders | Revenue (€) | Profit (€) |
|---|---:|---:|---:|
| Berlin | 3 | 750 | 300 |
| Hamburg | 2 | 300 | 120 |
| Munich | 1 | 100 | 40 |
| Total | 6 | 1150 | 460 |

- **Input:** 8 orders; 6 valid, 2 excluded by the exercise's missing-customer/product policy. This policy is synthetic, not a universal business rule.
- **Strengths:** Independent integration of cleaning, joins, validation, Boolean filtering, vectorization and named aggregation; correct business totals; fixes applied promptly.
- **Development:** Descriptive variable names (a GroupBy object is not a mask); standard spacing and readable multiline calls; avoid unnecessary copies; use Boolean `|`, `&`, `~` or `.isna().any(axis=1)` instead of adding Boolean conditions. Use explicit `.copy()` for filtered frames before modification when appropriate. Exact-row deduplication does not resolve conflicting records sharing a key; validation remains important.
- **Correction:** `groupby("region")` created an index; `to_csv(index=False)` initially omitted region names. Learner removed `index=False`, and final CSV includes all four columns.
- **Git verified:** [Initial joins](https://github.com/nabendata/learning-log/commit/9a64081ab57ea12c10014623b7f1b27e06ea89e4), [final project](https://github.com/nabendata/learning-log/commit/2388d4fa0bc0dbfaaa90e58e9286de32cb16720e), [final correction](https://github.com/nabendata/learning-log/commit/21ce33fea8062d504c4397599e7683a03f237f80), [regional_report.csv](https://github.com/nabendata/learning-log/blob/main/regional_report.csv).
- **Assessment:** Session complete. Actual submitted code, screenshots and final CSV reviewed; complete final script not independently executed. Qualitative feedback: reasoning 9/10, correctness 9/10, independence 8.5/10, readability 7.5/10, debugging 9/10; overall 8.6/10, not a standardized assessment.
- **Tutor process correction:** Initially restarted Pandas because the log was stale. Check latest GitHub commits and relevant session evidence before assigning each new lesson; do not treat commit messages alone as proof of mastery.
- **Next:** Day 10 — pivot tables, crosstabs, `melt()` and multidimensional reporting.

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
| Git/GitHub | Day 9 commits and CSV verified | Continue meaningful commits |
| SQL | Prior learning; current fluency not reassessed | Benchmark later; avoid needless repetition |
| Pandas inspection, filtering, cleaning, vectorization | Practiced/reviewed in applied Day 9 work; earlier sessions not re-reviewed | Use in larger datasets |
| Pandas grouping, named aggregation, sorting | Reviewed | Apply to multidimensional reporting |
| Pandas joins, cardinality, validation, reconciliation | Reviewed | Apply in projects; avoid basic repetition |
| Pivot tables, crosstabs, reshaping | Planned | Day 10 |
| NumPy, visualization | Planned | Following sessions |
| BI, APIs, pipelines at scale, cloud, LLMs, AI agents | Planned; basic pipeline concepts already practiced | Follow roadmap and adjust with progress |

## Day 10 — Next session

**Objective:** Pivot tables, crosstabs and reshaping with `melt()`; multidimensional business reporting. Introduce one verified exercise at a time, then an applied challenge. Build on existing aggregation skills without repeating basic groupby or joins.

**Preparation:** Review this log and latest GitHub changes. Check whether Day 10 has already begun before assigning exercises. Execute reference checks where feasible and distinguish independently verified results from code review.

**Completion evidence:** Review submitted code/output, document corrections and Git evidence, and update this log and roadmap.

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

Days 6–8 are reconstructed from recent recaps and verified commit metadata, not a fresh review of each source file. Day 9 is supported by direct screenshot, code and CSV inspection. Dates reflect session/commit ranges where sessions crossed midnight.
