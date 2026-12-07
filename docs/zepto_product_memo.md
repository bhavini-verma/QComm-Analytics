# Zepto: What to Fix First (Product Memo)

*Based on 133,475 Google Play reviews, 17 Sep to 5 Dec 2026. 7 Dec 2026.*

## Recommendation in brief

Zepto should fix how it resolves bad orders first: 40% of its complaint reviews mention customer support, double Blinkit's 20%, and 69% of those also describe a damaged, missing or unrefunded order.

1. **Fast self-serve resolution for bad orders:** one-tap "missing / damaged / expired item" reporting with a photo, and an instant refund or replacement for low-value items, instead of chat bots and email.
2. **Freshness and expiry checks at dispatch:** product quality (31%) is Zepto's second-largest complaint; expired and near-expiry items come up again and again.
3. **Order accuracy:** missing or wrong items appear in 19% of Zepto's complaints, double Blinkit's 9.5%.

These are linked: an order goes wrong (2, 3), then support fails to fix it (1). Fixing resolution first limits the damage while the warehouse fixes take longer.

## Evidence: Zepto vs competitors

Average rating 3.40 vs 4.15 (Blinkit) and 4.12 (Instamart); 36% of Zepto reviews are 1-star vs about 15% for the others.

Share of complaint reviews (1 to 3 stars, 5+ words) mentioning each problem. A review can mention several.

| Problem | Zepto | Blinkit | Instamart | Zepto vs rivals' average |
| --- | --- | --- | --- | --- |
| Customer support | 40.3% | 19.8% | 28.0% | +16.4 pts |
| Product quality | 30.6% | 21.0% | 28.7% | +5.7 pts |
| Refunds | 28.7% | 22.0% | 25.3% | +5.0 pts |
| Missing / wrong items | 19.0% | 9.5% | 14.9% | +6.8 pts |
| Delivery speed | 16.1% | 14.1% | 9.1% | +4.5 pts |
| App bugs / payment | 19.7% | 14.9% | 19.4% | +2.5 pts |
| Delivery partner behaviour | 12.5% | 10.9% | 8.9% | +2.6 pts |
| Pricing / charges | 22.2% | 27.7% | 31.3% | -7.3 pts |

Complaint reviews analysed: Zepto 4,965, Blinkit 13,403, Instamart 2,151.

Of Zepto's 2,001 complaint reviews mentioning support, 38.7% also mention product quality, 37.8% refunds and 29.1% missing items; 68.6% mention at least one. Support complaints were steady: 40.6% in October, 39.6% in November. Zepto has the fewest pricing complaints of the three.

## Priority ranking

| Priority | Problem | Share | Gap vs rivals | Oct to Nov |
| --- | --- | --- | --- | --- |
| 1 | Customer support | 40.3% | +16.4 pts | -1.0 pts (stable) |
| 2 | Product quality | 30.6% | +5.7 pts | -3.2 pts (weak evidence of easing) |
| 3 | Missing / wrong items | 19.0% | +6.8 pts | -0.9 pts (stable) |
| 4 | Refunds | 28.7% | +5.0 pts | -1.0 pts (stable) |
| Watch | App bugs / payment | 19.7% | +2.5 pts | +1.6 pts (not significant) |
| Not a priority | Pricing / charges | 22.2% | -7.3 pts | +2.5 pts (not significant) |

Refunds rank below missing items because refund complaints mostly follow from the other problems and are handled by fix 1.

## Proposed fixes, success metrics and tests

| Fix | What changes | Success metric (internal) | Review signal to watch |
| --- | --- | --- | --- |
| 1. Self-serve bad-order resolution | One-tap report with photo; instant refund or replacement below a value limit; human agent reachable in-app | First-contact resolution; time to refund | Support share falls from ~40% toward Instamart's 28% |
| 2. Freshness checks at dispatch | Expiry scan at packing; block near-expiry perishables | Expired-item reports per 1,000 orders | Quality share falls from 31% |
| 3. Order accuracy | Barcode check of every item before sealing | Missing-item reports per 1,000 orders | Missing-item share falls from 19% toward Blinkit's 10% |

**Proposed A/B test for fix 1 (design only, not run):** half of users reporting an order problem get the one-tap flow, half keep chat. Main metric: issues resolved without a second contact. Guardrail: refund cost per order.

## Data and limitations

- Reviews are not a random sample of customers.
- Keyword tagging scores about 76% F1 against a 500-review labelled answer key; missing items are under-counted (recall ~54%).
- Two full months for trends; no internal company data, so no financial impact is claimed.
- Next step: a user survey and promised vs actual delivery-time logging.
