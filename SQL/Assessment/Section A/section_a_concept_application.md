# Section A — Concept Application (M4-A1)

## Question 1: Missing Values & Data Type Conversion (Pandas)

### Missing Value Strategy for `delivery_time_mins`
- **Choice:** Impute missing values using the **median** (not dropping rows and not using the mean).
- **Justification (14% Missingness):** With 50,000 rows, 14% equals **7,000 rows**. Dropping that many rows (listwise deletion) causes substantial data loss and can bias results if late or failed deliveries are disproportionately missing.
- **Justification (Skewness):** Delivery time data is typically **right-skewed** (most deliveries take 20–40 minutes, while a long tail of delayed orders takes 70–120+ minutes). The **mean** gets pulled upward by extreme delays, whereas the **median** represents the true central delivery time without distortion.

### Exact Pandas Steps to Fix `customer_rating`
1. Strip whitespace and replace empty/non-numeric placeholders if any:
   ```python
   df['customer_rating'] = df['customer_rating'].astype(str).str.strip()
   ```
2. Convert strings to numeric `float64`, turning any invalid text into `NaN`:
   ```python
   df['customer_rating'] = pd.to_numeric(df['customer_rating'], errors='coerce').astype('float64')
   ```
3. Verify the dtype and handle any newly coerced `NaN` values before analysis (`df['customer_rating'].dtype`).

---

## Question 2: NumPy Boolean Indexing & Vectorization

### How Boolean Indexing & Statistical Functions Work Together
1. Compute the mean and standard deviation directly on the 30-day `orders` array:
   ```python
   mean_orders = np.mean(orders)
   std_orders = np.std(orders)
   ```
2. Build a **boolean mask** — an array of `True`/`False` values of the same length (30) where `True` marks days exceeding `mean + 1.5 * std`:
   ```python
   surge_mask = orders > (mean_orders + 1.5 * std_orders)
   ```
3. Apply the mask to the matching `revenue` array and sum:
   ```python
   surge_revenue = np.sum(revenue[surge_mask])
   ```

### Why It Is Faster Than a Python Loop
- A **boolean mask** acts as a vectorized filter without creating intermediate index lists in Python.
- NumPy stores data in **contiguous memory blocks** with fixed types and executes element-wise comparisons and aggregations in **compiled C loops**, avoiding per-element Python interpreter overhead, dynamic type checking, and bytecode dispatch.

---

## Question 3: EDA Analysis Types & Seaborn Charts

### (a) Delivery Time vs. Customer Rating
- **Analysis Type:** **Bivariate analysis** (two continuous/numeric variables: `delivery_time_mins` and `customer_rating`).
- **Best Seaborn Chart:** `sns.scatterplot()` (or `sns.regplot()` with a trend line).
- **Why Better Than a Line Plot:** A line plot connects points sequentially from left to right, implying an ordered time series. On unaggregated order data, multiple orders share similar delivery times, producing a messy zig-zag. A scatter plot clearly reveals correlation direction, spread, and outliers.

### (b) Average Order Value Across Restaurant Categories
- **Analysis Type:** **Bivariate analysis** (one categorical variable `restaurant_category` vs. one numeric variable `average_order_value`).
- **Best Seaborn Chart:** `sns.boxplot()` (or `sns.violinplot()`).
- **Why Better Than a Line Plot:** Categories (e.g., Biryani, Pizza, Desserts) have no continuous numerical order between them, so connecting them with a line is misleading. A box plot displays the full distribution per category — median, interquartile range (IQR), spread, and high-value outliers — side by side.

---

## Question 4: SQL JOIN Type for Zero-Order Restaurants

- **Required JOIN:** **`LEFT JOIN`** with `restaurants` on the left and `orders` on the right:
  ```sql
  SELECT r.restaurant_id, r.name, COALESCE(SUM(o.order_value), 0) AS total_revenue
  FROM restaurants r
  LEFT JOIN orders o ON r.restaurant_id = o.restaurant_id
  GROUP BY r.restaurant_id, r.name;
  ```
- **What Happens with `INNER JOIN`:** An `INNER JOIN` only keeps rows where `restaurant_id` matches in **both** tables. Any restaurant with zero orders has no matching row in `orders`, so it is **silently dropped** from the report.
- **Justification:** `LEFT JOIN` preserves **all rows from the left table (`restaurants`)** even when no match exists in `orders`, filling `orders` columns with `NULL` for unmatched rows. Wrapping `SUM(o.order_value)` in `COALESCE(..., 0)` converts those `NULL` totals into `0` revenue.

---

## Question 5: Window Functions (`RANK` / `DENSE_RANK` & `LAG`)

- **Two Window Functions:**
  1. **`DENSE_RANK()`** (or `RANK()`) `OVER (PARTITION BY city ORDER BY completed_deliveries DESC)` — ranks delivery agents within each city.
  2. **`LAG(completed_deliveries)`** `OVER (PARTITION BY city ORDER BY completed_deliveries DESC)` — retrieves the delivery count of the agent ranked directly above in the same city.
- **Why Window Functions with `PARTITION BY` Are Better Than `GROUP BY` + Self-Join / Correlated Subquery:**
  - `GROUP BY` collapses rows into one row per group, losing individual agent rows unless you join back to the table.
  - Self-joins or correlated subqueries require scanning/joining the table multiple times, become fragile when two agents tie on delivery count, and are harder to read and maintain.
  - Window functions compute rankings and adjacent-row comparisons in a clean, single logical pass per `city` partition while preserving every agent row.

---

## Question 6: CTE (`WITH` Clause) vs. Nested Subquery

| Dimension | CTE (`WITH` Clause) | Nested Subquery in `WHERE` |
| :--- | :--- | :--- |
| **Readability** | High — reads top-to-bottom in clear logical steps (`top_categories` first, then `orders`). | Low — forces reading inside-out, especially with multiple nesting levels. |
| **Reusability** | High — the named CTE can be referenced multiple times in the main query. | None — must be copy-pasted if needed again. |
| **Debuggability** | Easy — you can run `SELECT * FROM top_categories` independently to verify intermediate rows. | Harder — requires extracting inner queries manually to inspect results. |

### When to Prefer a Nested Subquery Over a CTE
- For a **simple, one-off scalar or `EXISTS` / `IN` filter** that is never reused and only 1 level deep (e.g., `WHERE order_value > (SELECT AVG(order_value) FROM orders)`), a short subquery is more concise and lets the optimizer inline it directly without defining a separate named block.
