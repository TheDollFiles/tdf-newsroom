# ---------------------------------------------------------------
# Example from The Doll Files operation.
# Specified by the founder; written by a Grok Bot agent.
# Copied from the working file on Dec 5, 2026. Code below this
# header is unchanged except lines marked [REDACTED].
# ---------------------------------------------------------------
# Source: build.py (an X post-metrics normalizer, not the site builder).
# Reads saved X API post pages, classifies each post, writes a normalized JSON
# and prints before/after summaries by type, day and hour.
# Redactions: the account's numeric id, the local time zone, and the zone abbreviation in names and labels.

import json,glob,statistics as st
from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
# [REDACTED] local time zone; the original used the owner's zone. UTC stands in here.
LOCAL_TZ=ZoneInfo('UTC')
def load(f):
    t=open(f).read(); d,_=json.JSONDecoder().raw_decode(t[t.index('{'):]); return d
posts={};users={};inc_posts={}
for f in sorted(glob.glob('raw_posts_p*.txt'))+['raw_originals_pre.txt']:
    d=load(f)
    for p in d.get('data',[]): posts[p['id']]=p
    for u in d.get('includes',{}).get('users',[]): users[u['id']]=u
    for p in d.get('includes',{}).get('tweets',d.get('includes',{}).get('posts',[])): inc_posts[p['id']]=p
CUT=datetime(2026,10,17,5,0,tzinfo=timezone.utc)
rows=[]
for p in posts.values():
    dt=datetime.fromisoformat(p['created_at'].replace('Z','+00:00'))
    refs=[r['type'] for r in p.get('referenced_tweets',[])]
    typ='article' if 'article' in p else ('repost' if 'retweeted' in refs else 'quote' if 'quoted' in refs else 'reply' if 'replied_to' in refs else 'original')
    # [REDACTED] numeric account id replaced with OWN_ACCOUNT_ID on the next line
    if typ=='reply' and p.get('in_reply_to_user_id')=='OWN_ACCOUNT_ID': typ='self-reply/thread'
    m=p['public_metrics']
    target=None
    for r in p.get('referenced_tweets',[]):
        if r['type'] in('replied_to','quoted'):
            q=inc_posts.get(r['id']); 
            if q: 
                u=users.get(q.get('author_id'),{}); target={'id':r['id'],'author':u.get('username'),'followers':u.get('public_metrics',{}).get('followers_count'),'impressions':q.get('public_metrics',{}).get('impression_count')}
    text=p.get('note_tweet',{}).get('text',p['text'])
    # [REDACTED] zone variable and dict keys originally used the owner's zone abbreviation
    local = dt.astimezone(LOCAL_TZ)
    rows.append(dict(id=p['id'],created_utc=p['created_at'],created_local=local.strftime('%Y-%m-%d %H:%M LOCAL'),hour_local=local.hour,period='after' if dt>=CUT else 'before',type=typ,text=text,article_title=p.get('article',{}).get('title'),
      impressions=m.get('impression_count'),likes=m.get('like_count'),reposts=m.get('retweet_count',m.get('repost_count')),replies=m.get('reply_count'),quotes=m.get('quote_count'),bookmarks=m.get('bookmark_count'),
      target=target,url=f"https://x.com/TheDollFiles/status/{p['id']}",chars=len(text)))
rows.sort(key=lambda r:r['created_utc'])
json.dump(rows,open('posts_normalized.json','w'),ensure_ascii=False,indent=1)
print(len(rows))
from collections import Counter,defaultdict
for per in ['before','after']:
    R=[r for r in rows if r['period']==per]
    print(per,Counter(r['type'] for r in R), min(r['created_local'] for r in R))
    for t in ['original','quote','article','reply','self-reply/thread']:
        S=[r for r in R if r['type']==t]
        if S: print('  ',t,len(S),'avg imp %.1f'%st.mean(r['impressions'] for r in S),'median %.1f'%st.median(r['impressions'] for r in S),'likes %d'%sum(r['likes'] for r in S),'replies %d'%sum(r['replies'] for r in S))
# per day after
byday=defaultdict(list)
for r in rows: byday[r['created_local'][:10]].append(r)
for d in sorted(byday):
    R=byday[d]; print(d,len(R),Counter(r['type'] for r in R), 'imp sum',sum(r['impressions'] for r in R),'likes',sum(r['likes'] for r in R))
print('hours',Counter(r['hour_local'] for r in rows if r['type'] in('original','quote','article')))
print('reply hours',Counter(r['hour_local'] for r in rows if r['type']=='reply'))
print('---top')
for r in sorted([r for r in rows if r['type']!='repost'],key=lambda r:-r['impressions'])[:15]: print(r['created_local'],r['type'],r['impressions'],r['likes'],r['replies'],r['target'],r['text'][:100].replace('\n',' '))
print('---originals all')
for r in rows:
    if r['type'] in('original','quote','article','repost'): print(r['created_local'],r['type'],r['impressions'],r['likes'],r['reposts'],r['replies'],r['bookmarks'],r['chars'],r['target'],r['text'][:140].replace('\n',' '))
