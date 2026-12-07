import sys, pandas as pd
from tagger import tag,THEMES
s=pd.read_csv('manual_labels_500_filled.csv')
def ev(df):
    g=[set(x for x in r if isinstance(x,str)) for r in df[['t1','t2','t3']].values]; p=[set(tag(c,st)) for c,st in zip(df.content,df.score)]
    TP=sum(len(a&b) for a,b in zip(g,p));FP=sum(len(b-a) for a,b in zip(g,p));FN=sum(len(a-b) for a,b in zip(g,p));P=TP/(TP+FP);R=TP/(TP+FN)
    per={}
    for th in list(THEMES)+['Other']:
        tp=sum(th in a and th in b for a,b in zip(g,p));fp=sum(th not in a and th in b for a,b in zip(g,p));fn=sum(th in a and th not in b for a,b in zip(g,p))
        pr=tp/(tp+fp) if tp+fp else 0;rc=tp/(tp+fn) if tp+fn else 0;per[th]=(round(pr,2),round(rc,2),round(2*pr*rc/(pr+rc),2) if pr+rc else 0)
    return round(P,2),round(R,2),round(2*P*R/(P+R),2),per
for n,df in [('dev',s[s.no<=250]),('test',s[s.no>250])]:
    P,R,F,per=ev(df);print(n,P,R,F)
    if n=='test':
        for k,v in per.items(): print('  ',k,v)
d=pd.read_csv('qc_reviews_clean.csv');d['content']=d.content.fillna('');c=d[(d.score<=3)&(d.word_count>=5)].copy()
c['other']=[tag(t,s)==['Other'] for t,s in zip(c.content,c.score)];print('Other rate:',round(c.other.mean()*100,1),'%')
if len(sys.argv)>1:
    for i,t in enumerate(c[c.other].sample(100,random_state=int(sys.argv[1])).content): print(i,'|',t.replace('\n',' ')[:150])
