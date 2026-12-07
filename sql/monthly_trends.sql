USE quickcommerce_iq;

-- Monthly change in each complaint theme's share, per app (October vs November 2026).
-- A complaint review = 1 to 3 stars with 5 or more words.

-- A view holding only the complaint reviews for the two months compared.
CREATE OR REPLACE VIEW complaint_reviews AS
SELECT review_id, app_id, review_month
FROM reviews
WHERE score <= 3 AND word_count >= 5 AND review_month IN ('2026-10','2026-11');

-- Share of each theme within each app's complaints for each month (inner subquery),
-- then LAG() gets the previous month's share to compute the change.
SELECT app_name, theme_name, review_month, pct,
       ROUND(pct - LAG(pct) OVER (PARTITION BY app_name, theme_name ORDER BY review_month), 1) AS change_pts
FROM (
    SELECT a.app_name,
           t.theme_name,
           tm.review_month,
           ROUND(100 * tm.k / mt.n, 1) AS pct
    FROM (  -- number of complaint reviews mentioning each theme, per app and month
            SELECT c.app_id, c.review_month, rt.theme_id, COUNT(*) AS k
            FROM complaint_reviews c
            JOIN review_themes rt ON rt.review_id = c.review_id
            GROUP BY c.app_id, c.review_month, rt.theme_id
         ) AS tm
    JOIN (  -- total complaint reviews per app and month
            SELECT app_id, review_month, COUNT(*) AS n
            FROM complaint_reviews
            GROUP BY app_id, review_month
         ) AS mt
      ON mt.app_id = tm.app_id AND mt.review_month = tm.review_month
    JOIN apps   a ON a.app_id   = tm.app_id
    JOIN themes t ON t.theme_id = tm.theme_id
) AS shares
ORDER BY app_name, theme_name, review_month;
