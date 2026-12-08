# Session 1: Database Introduction & SQL Basics

**Module:** SQL  
**Session:** 1  
**Coaching Class:** Sankalp Coaching Institute  
**Notebook:** [coaching_tables.ipynb](./coaching_tables.ipynb)

---

## Topics Covered

- Relational table design with SQL-compatible `snake_case` column names
- Primary key uniqueness and foreign key integrity checks
- Multi-table joins (`merge()`) and aggregations (`groupby()`) analogous to SQL `JOIN` + `GROUP BY`
- Full-table scan vs. indexed lookup performance benchmarking

---

## Tasks Covered

1. **Generate Coaching Tables & Export CSVs:**
   - Created `students` (40 rows), `batches` (5 rows), and `exam_marks` (120 rows) using `np.random.seed(42)`.
   - Used lowercase column names with underscores only.
   - Added export calls for `students.csv`, `batches.csv`, and `exam_marks.csv`.

2. **Key Integrity Function (`check_keys`):**
   - Implemented `check_keys(students, batches, exam_marks)` returning duplicate `student_id` count, orphan `batch_id` count in `students`, and orphan `student_id` count in `exam_marks`.
   - Tested on clean tables (`(0, 0, 0)`) and modified copies with one duplicate student and one `exam_marks` row with `student_id=99` (`(1, 0, 1)`).

3. **Batch Report (`batch_report.csv`):**
   - Merged `exam_marks` with `students` and `batches`, grouped by batch to compute `student_count`, `avg_marks` (rounded to 1 decimal), and `total_fee_inr`.
   - Added export call for `batch_report.csv`.

4. **Lookup Performance Benchmark (`marks_big`):**
   - Built a 200,000-row `marks_big` DataFrame.
   - Timed 100 lookups of `mark_id == 150000` with boolean filtering vs. `set_index('mark_id')` + `.loc` using `time.perf_counter()`, printing both timings and the speed-up ratio.

---

## Note on Execution

Per project workflow, the notebook code has been written without executing it. Run **Restart & Run All** in `coaching_tables.ipynb` to execute all cells and generate `students.csv`, `batches.csv`, `exam_marks.csv`, and `batch_report.csv`.
