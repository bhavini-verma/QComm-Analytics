import sys, pandas as pd
from google_play_scraper import reviews, app, Sort
cands={'Blinkit':['com.grofers.customerapp'],'Zepto':['com.zeptoconsumerapp'],
 'Instamart':['in.swiggy.android.instamart','in.swiggy.instamart'],'Swiggy':['in.swiggy.android']}
N=int(sys.argv[1]); out=[]
for name,ids in cands.items():
    for i in ids:
        try:
            a=app(i,lang='en',country='in'); print(name,i,a['title'],a['installs'],flush=True)
        except Exception as e: print(name,i,'NOT FOUND'); continue
        if name=='Swiggy': break
        got,tok=[],None
        while len(got)<N:
            r,tok=reviews(i,lang='en',country='in',sort=Sort.NEWEST,count=min(200,N-len(got)),continuation_token=tok)
            if not r: break
            got+=r
        d=pd.DataFrame(got); d['app']=name; out.append(d); print(' ->',len(d),d['at'].min(),d['at'].max(),flush=True); break
df=pd.concat(out)[['app','reviewId','content','score','thumbsUpCount','at','appVersion']]
df.drop_duplicates('reviewId').to_csv('qc_reviews_raw.csv',index=False); print(df.groupby('app').size())
