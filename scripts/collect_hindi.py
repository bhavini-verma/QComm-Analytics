# Collect reviews with the Hindi setting (lang='hi') back to 17 Sep 2026, for all three apps
import time, pandas as pd
from google_play_scraper import reviews, Sort
APPS = {'Blinkit':'com.grofers.customerapp','Zepto':'com.zeptoconsumerapp','Instamart':'in.swiggy.android.instamart'}
MAX_SECONDS = 170  # time cap per app
MAX_SECONDS = 170  # time cap per app
START = pd.Timestamp('2026-09-17'); out = []
for name, aid in APPS.items():
    got, tok, t0 = [], None, time.time()
    while time.time()-t0 < MAX_SECONDS:
        r, tok = reviews(aid, lang='hi', country='in', sort=Sort.NEWEST, count=200, continuation_token=tok)
        if not r: break
        got += r
        if pd.Timestamp(r[-1]['at']) < START: break
    d = pd.DataFrame(got); d['app'] = name; out.append(d)
    print(name, len(d), d['at'].min(), d['at'].max(), 'reached start' if d['at'].min() < START else 'TIME LIMIT HIT', flush=True)
pd.concat(out)[['app','reviewId','content','score','thumbsUpCount','at','appVersion']].to_csv('hindi_raw.csv', index=False)
