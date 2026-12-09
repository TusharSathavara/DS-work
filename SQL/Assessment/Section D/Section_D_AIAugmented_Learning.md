# Section D — AI-Augmented Learning (M4-A1)

## 1. Exact Prompt Given to the AI Tool
> Write a Python 3 script that connects to a SQLite database `orders.db` containing a `food_delivery_orders` table (`order_id`, `restaurant_name`, `category`, `order_value`, `rating`, `delivery_time_mins`), queries the top 3 restaurants by average customer rating (excluding restaurants with fewer than 5 orders), computes each restaurant's revenue share as a percentage of total revenue across the top 3 restaurants in Pandas, and plots a horizontal bar chart of average rating with the revenue share percentage labeled on each bar. Handle missing database files or empty query results gracefully.

---

## 2. AI's Original Code vs. Corrected Version
- **AI Original Code:** [`step1_ai_original.py`](./step1_ai_original.py)
- **Corrected Version:** [`step2_corrected_solution.py`](./step2_corrected_solution.py)
- **Database Setup:** [`setup_section_d_db.py`](./setup_section_d_db.py) -> `orders.db`
- **Output Chart:** [`top3_restaurants_rating.png`](./top3_restaurants_rating.png)

### Verified Output (Corrected Version)
| restaurant_name | avg_rating | total_revenue | order_count | revenue_share_pct |
| :--- | :---: | :---: | :---: | :---: |
| Wok Express | 4.17 | 4790.02 | 10 | 34.8% |
| Biryani House | 4.09 | 4735.02 | 10 | 34.4% |
| Pizza Corner | 4.05 | 4239.73 | 10 | 30.8% |

---

## 3. Explanation of Changes (4 Lines)
In the AI's original code, `HAVING COUNT(*) >= 5` was placed before `GROUP BY`, which causes a SQL syntax error, and integer division (`//`) truncated every restaurant's revenue share percentage to `0.0%`. It also lacked an empty-DataFrame check before plotting and left the chart title and axis labels missing. I moved `HAVING` after `GROUP BY`, switched to floating-point division rounded to 2 decimals, and added an `if df.empty:` guard plus clear title and axis labels.
