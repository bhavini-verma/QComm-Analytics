# Keep fetching Blinkit reviews (newest first) until they reach the start date
import time, pandas as pd
from google_play_scraper import reviews, Sort
MAX_SECONDS = 530  # time cap for one run
TARGET = pd.Timestamp('2026-09-16'); got, tok, t0 = [], None, time.time()
while time.time()-t0 < MAX_SECONDS:
    r, tok = reviews('com.grofers.customerapp', lang='en', country='in', sort=Sort.NEWEST, count=200, continuation_token=tok)
    if not r: break
    got += r
    if pd.Timestamp(r[-1]['at']) <= TARGET: break
d = pd.DataFrame(got); d['app'] = 'Blinkit'
d[['app','reviewId','content','score','thumbsUpCount','at','appVersion']].to_csv('blinkit_extended_raw.csv', index=False)
print(len(d), d['at'].min(), d['at'].max(), round(time.time()-t0), 's')
