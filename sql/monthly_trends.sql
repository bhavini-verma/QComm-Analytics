USE quickcommerce_iq;

WITH complaints AS (
  SELECT review_id, app_id, review_month FROM reviews
  WHERE score <= 3 AND word_count >= 5 AND review_month IN ('2026-10','2026-11')
), month_totals AS (
  SELECT app_id, review_month, COUNT(*) AS n FROM complaints GROUP BY app_id, review_month
), theme_month AS (
  SELECT c.app_id, c.review_month, rt.theme_id, COUNT(*) AS k
  FROM complaints c JOIN review_themes rt ON rt.review_id = c.review_id
  GROUP BY c.app_id, c.review_month, rt.theme_id
), shares AS (
  SELECT a.app_name, t.theme_name, tm.review_month,
         ROUND(100*tm.k/mt.n,1) AS pct
  FROM theme_month tm
  JOIN month_totals mt ON mt.app_id=tm.app_id AND mt.review_month=tm.review_month
  JOIN apps a ON a.app_id=tm.app_id JOIN themes t ON t.theme_id=tm.theme_id
)
SELECT app_name, theme_name, review_month, pct,
       ROUND(pct - LAG(pct) OVER (PARTITION BY app_name, theme_name ORDER BY review_month),1) AS change_pts
FROM shares ORDER BY app_name, theme_name, review_month;
