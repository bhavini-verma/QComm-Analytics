# QComm-Analytics: what customers complain about on Blinkit, Zepto and Swiggy Instamart

An end-to-end analysis of **133,475 Google Play reviews** (17 Sep to 5 Dec 2026) of India's three biggest quick-commerce apps. The project ends in a product recommendation: what Zepto should fix first, and why.

## Key findings

- **Zepto's reviews are the least happy:** average rating 3.40 vs 4.15 (Blinkit) and 4.12 (Instamart); 36% of Zepto reviews are 1-star vs about 15% for the others.
- **Zepto's biggest gap is customer support:** 40.3% of its complaint reviews mention support, double Blinkit's 19.8%.
- **Support complaints are really about orders that went wrong:** 68.6% of Zepto's support complaints also mention a damaged, missing or unrefunded order.
- **Blinkit and Instamart customers complain most about prices and fees** (28% and 31% of complaints).
- **October to November 2026:** Blinkit's fee complaints rose (26.8% to 29.1%, p = 0.009) and its quality complaints fell (22.4% to 19.8%, p = 0.001). Zepto's support problem held steady at about 40%.

*Complaint reviews = 1 to 3 stars with 5+ words. Shares are of each app's own complaint reviews, so Blinkit's much larger volume does not distort comparisons.*

## Dashboard

Built in Power BI (`dashboard/QComm_Analytics_Dashboard.pbix`).

**Executive overview:** headline numbers, complaint share by problem and app, app and month filters.

![Executive overview](images/1_executive_overview.png)

**Language view:** English, Hinglish, Hindi script and other Indian scripts compared, with review counts shown.

![Language view](images/2_language_view.png)

**Customer voice:** the most-helpful complaint reviews for each app and problem.

![Customer voice](images/3_customer_voice.png)

## Pipeline

| Step | What was done | Tools |
| --- | --- | --- |
| 1. Collect | 135,000+ reviews via google-play-scraper; English, Hindi and 9 regional language settings; date window matched across apps | Python |
| 2. Clean | Common window, duplicate check by review ID (0 found), all lengths and languages kept, helper columns added | pandas |
| 3. Store | Normalised 4-table schema (apps, reviews, themes, review_themes) with keys and indexes; utf8mb4 for emojis and Indian scripts | MySQL |
| 4. Label | 500-review random sample labelled into 11 themes and sentiment as an answer key | Labelled sample |
| 5. Tag | Keyword rules in English and Hinglish, tuned in 2 rounds on unmatched reviews; scored on a held-out set | Python, regex |
| 6. Analyse | Theme share per app (joins, GROUP BY, subqueries, a view), monthly change (LAG window function), two-proportion z-tests | SQL, Python |
| 7. Visualise | 3-page dashboard: executive overview, language view, customer quotes; data model of review and theme tables with DAX measures | Power BI |
| 8. Recommend | Product memo: prioritised fixes for Zepto with success metrics and a proposed A/B test | Writing |

## Tagging accuracy (held-out 250 reviews)

Overall precision 0.75, recall 0.77, **F1 0.76**. Best: product quality, customer support, refunds (F1 about 0.85). Weakest: app bugs / payment (0.53) and missing items (0.66).

## Limitations

- Reviews are not a random sample of customers.
- Keyword rules are mostly English: Hindi-script and regional reviews mostly fall into "Other".
- Only two full months for trends.
- No internal company data (delivery times, order volumes, costs), so no financial impact is claimed.
- Next step: a user survey and promised vs actual delivery-time logging to validate the findings.

## Files

| File | Purpose |
| --- | --- |
| `scripts/collect*.py` | Review collection |
| `scripts/clean.py` | Cleaning and the common date window |
| `sql/schema_mysql.sql` | Database schema |
| `scripts/tagger.py`, `scripts/evaluate.py` | Keyword tagger and accuracy scoring |
| `sql/monthly_trends.sql` | Monthly change: a complaints view, subqueries and the LAG window function |
| `dashboard/QComm_Analytics_Dashboard.pbix` | Power BI dashboard: executive overview, language view, customer voice (open in Power BI Desktop) |
| `docs/zepto_product_memo.md` | Product memo: what Zepto should fix first |
| `data/sample_labelled_reviews.csv` | 50 sample reviews with their labels (no usernames) |

Raw review data is not committed: it contains user-written text from Google Play. Run the collection scripts to rebuild it.
