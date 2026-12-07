# Collect reviews with each regional Indian language setting back to 17 Sep 2026
import time, pandas as pd
from google_play_scraper import reviews, Sort
APPS = {'Blinkit':'com.grofers.customerapp','Zepto':'com.zeptoconsumerapp','Instamart':'in.swiggy.android.instamart'}
LANGS = ['ta','te','bn','mr','kn','ml','gu','pa','or']; START = pd.Timestamp('2026-09-17'); out = []
MAX_SECONDS = 25  # time cap per app per language
MAX_SECONDS = 25  # time cap per app per language
for lang in LANGS:
    for name, aid in APPS.items():
        got, tok, t0 = [], None, time.time()
        try:
            while time.time()-t0 < MAX_SECONDS:
                r, tok = reviews(aid, lang=lang, country='in', sort=Sort.NEWEST, count=200, continuation_token=tok)
                if not r: break
                got += r
                if pd.Timestamp(r[-1]['at']) < START: break
        except Exception as e: print(lang, name, 'ERROR', e)
        if got:
            d = pd.DataFrame(got); d['app'] = name; d['collected_with'] = lang; out.append(d)
        print(lang, name, len(got), flush=True)
pd.concat(out)[['app','reviewId','content','score','thumbsUpCount','at','appVersion','collected_with']].to_csv('regional_raw.csv', index=False)
