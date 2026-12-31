"""Measure the top 10,000 repos and the profile READMEs of the 1,000 most-followed developers."""
import json,subprocess,re,sys,time,pathlib
from concurrent.futures import ThreadPoolExecutor
import urllib.request
OUT=pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True); TOK=subprocess.run(['gh','auth','token'],capture_output=True,text=True).stdout.strip()
def gql(q,tries=6):
    for t in range(tries):
        try:
            r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q}).encode(),{'Authorization':'bearer '+TOK,'User-Agent':'readme-study'})
            d=json.load(urllib.request.urlopen(r,timeout=60))
            if d.get('data'): return d['data']
        except Exception as e: err=e
        time.sleep(3*(t+1))
    return None
cnt=lambda a,b:gql(f'{{search(query:"stars:{a}..{b}",type:REPOSITORY){{repositoryCount}}}}')['search']['repositoryCount']
def feats(t):
    low=t.lower(); head=t[:3000]
    f=lambda p,s=t:len(re.findall(p,s,re.I))
    imgs=re.findall(r'!\[[^\]]*\]\(([^)\s]+)|<img[^>]+src=["\']([^"\']+)',t,re.I); imgs=[a or b for a,b in imgs]
    badge=[i for i in imgs if re.search(r'shields\.io|badge|badgen|codecov|\.svg\?branch',i,re.I)]
    hi=[a or b for a,b in re.findall(r'!\[[^\]]*\]\(([^)\s]+)|<img[^>]+src=["\']([^"\']+)',head,re.I)]
    return dict(chars=len(t),words=len(re.findall(r'\w+',re.sub(r'<[^>]+>|\(http[^)]*\)','',t))),imgs=len(imgs),badges=len(badge),
      hero=any(i not in badge for i in hi),gif='.gif' in low,video=bool(re.search(r'\.mp4|user-attachments/assets|youtube\.com|youtu\.be',low)),
      svg=any('.svg' in i.lower() and i not in badge for i in imgs),picture='<picture' in low,dark='prefers-color-scheme' in low,details='<details' in low,
      code=t.count('```')//2,table=bool(re.search(r'^\|.*\|',t,re.M)),center='align="center"' in low or "align='center'" in low,heads=f(r'(?m)^#{1,6} '),
      links=f(r'\]\(http|href='),emoji=len(re.findall('[\U0001F300-\U0001FAFF]',t)),ascii=bool(re.search(r'[█▀▄╔╗═║]{4,}',t)),mermaid='```mermaid' in low,
      stats='github-readme-stats' in low or 'streak-stats' in low,typing='readme-typing-svg' in low,snake='snake' in low and 'svg' in low,
      issue_play='issues/new' in low,humor=f(r'\b(lol|joke|funny|cursed|hate|sucks|stupid|damn|blazing|sorry|please don.t|warning:|no longer|because why not)\b'))
RD=' '.join(f'{a}:object(expression:"HEAD:{n}"){{... on Blob{{text}}}}' for a,n in [('a','README.md'),('b','readme.md'),('c','README.rst'),('d','Readme.md')])
def band(ab):
    a,b=ab; cur='';out=[]
    while True:
        d=gql(f'{{search(query:"stars:{a}..{b} sort:stars",type:REPOSITORY,first:25{cur}){{pageInfo{{hasNextPage endCursor}}nodes{{... on Repository{{nameWithOwner stargazerCount description primaryLanguage{{name}} {RD}}}}}}}}}')
        if not d: print('lost page',ab,flush=True); break
        s=d['search']
        for n in s['nodes']:
            if not n: continue
            t=next((n[k]['text'] for k in 'abcd' if n.get(k) and n[k].get('text')),'')
            out.append(dict(name=n['nameWithOwner'],stars=n['stargazerCount'],desc=n['description'],lang=(n['primaryLanguage'] or {}).get('name'),start=t[:1500],**feats(t)))
        if not s['pageInfo']['hasNextPage']: break
        cur=f',after:"{s["pageInfo"]["endCursor"]}"'
    return out
def repos():
    lo,hi=1000,60000
    while hi-lo>20:
        m=(lo+hi)//2
        if cnt(m,9999999)>=10000: lo=m
        else: hi=m
    print('threshold',lo,flush=True); bands=[];st=[(lo,9999999)]
    while st:
        a,b=st.pop(); c=cnt(a,b)
        if c>950 and b-a>1: m=int((a*min(b,600000))**.5); st+=[(a,m),(m+1,b)]
        else: bands.append((a,b))
    print(len(bands),'bands',flush=True); n=0
    with open(OUT/'repos.jsonl','w',encoding='utf-8') as f, ThreadPoolExecutor(4) as ex:
        for r in ex.map(band,bands):
            for x in r: f.write(json.dumps(x)+'\n')
            n+=len(r); f.flush(); print('repos',n,flush=True)
def most_followed():
    out=[]
    for p in range(1,11):
        out+=subprocess.run(["gh","api","-X","GET","search/users","-f","q=type:user followers:>3000","-f","sort=followers","-f","per_page=100","-f",f"page={p}","--jq",".items[].login"],capture_output=True,text=True).stdout.split()
    return out
def grab(ch):
    q='{'+' '.join(f'u{i}:user(login:"{l}"){{followers{{totalCount}} repository(name:"{l}"){{stargazerCount {RD}}}}}' for i,l in enumerate(ch))+'}'
    d=gql(q,3) or {}; o=[]
    for i,l in enumerate(ch):
        u=d.get(f'u{i}'); n=(u or {}).get('repository'); t=next((n[k]['text'] for k in 'abcd' if n.get(k) and n[k].get('text')),'') if n else ''
        if u: o.append(dict(name=l,followers=u['followers']['totalCount'],stars=n['stargazerCount'] if n else 0,start=t[:2500],**feats(t)))
    return o
repos()
us=most_followed()
with open(OUT/'profiles.jsonl','w',encoding='utf-8') as f, ThreadPoolExecutor(3) as ex:
    for r in ex.map(grab,[us[i:i+25] for i in range(0,len(us),25)]):
        for x in r: f.write(json.dumps(x)+'\n')
