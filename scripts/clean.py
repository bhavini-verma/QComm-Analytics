# Cleaning: keep every review, only drop repeated reviewIds, and keep the common date window for all apps
import pandas as pd
a = pd.read_csv('qc_reviews_raw.csv', parse_dates=['at']); b = pd.read_csv('blinkit_extended_raw.csv', parse_dates=['at'])
d = pd.concat([a[a.app != 'Blinkit'], b]); n0 = len(d)
d = d[(d['at'] >= '2026-09-17') & (d['at'] < '2026-12-06')]; n1 = len(d)
dup = d.duplicated('reviewId').sum(); d = d.drop_duplicates('reviewId')
d['content'] = d['content'].fillna('').astype(str)
d['word_count'] = d['content'].str.split().str.len()
d['month'] = d['at'].dt.to_period('M').astype(str)
d['same_text_count'] = d.groupby(['app','content'])['reviewId'].transform('size')  # kept, only flagged
d.to_csv('qc_reviews_clean.csv', index=False)
print('combined', n0, 'in window', n1, 'dup reviewIds removed', dup, 'final', len(d))
print(d.groupby('app').size()); print(d.groupby(['app','month']).size().unstack())
print('reviews <=3 words:', (d.word_count<=3).mean().round(3), '| sharing identical text:', (d.same_text_count>1).mean().round(3))
print(d[d.same_text_count>1].content.value_counts().head(5))
