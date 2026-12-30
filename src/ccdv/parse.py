import re,json,html,collections
R='src1/'
strip=lambda s:html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<code>(.*?)</code>',r'`\1`',re.sub(r'<br\s*/?>|</p>\s*<p>','\n',s),flags=re.S))).strip()
out=[]
# Timo
t=open(R+'p1.html').read()
for li in re.findall(r'<li id="ccdv-f-question-\d+".*?</details>\s*</li>',t,re.S):
    dom=strip(re.search(r'study-domain">(.*?)</p>',li,re.S)[1])
    body=li[li.find('study-domain'):li.find('<ul class="study-options')]; body=body[body.find('</p>')+4:]
    body=re.sub(r'<p class="study-choose">.*?</p>',lambda m:' '+m[0],body,flags=re.S)
    opts={k:strip(v) for k,v in re.findall(r'<li><strong>([A-F])\.</strong>(.*?)</li>',li,re.S)}
    ans=re.findall(r'\b([A-F])\b',strip(re.search(r'<strong>Answer:(.*?)</strong>',li,re.S)[1]))
    ex='\n'.join(strip(p) for p in re.findall(r'<p>(.*?)</p>',li[li.find('<strong>Answer:'):],re.S))
    out.append(dict(src='timo',dom=int(dom[0]),q=re.sub(r'\n\s*\n+','\n',strip(body)),options=opts,ans=ans,ex=ex))
# Szymon
t=open(R+'p2.html').read();i=t.find('window.CCA_EXAM_DATA = ')+23
d,_=json.JSONDecoder().raw_decode(t[i:])
json.dump(d,open('sz.json','w'),indent=1)
# CertSafari
t=open(R+'p3.html').read()
for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
    j=json.loads(s)
    for g in j.get('@graph',[j]):
        if g.get('@type')=='Quiz':
            for q in g['hasPart']:
                aa=q['acceptedAnswer'];aa=aa if isinstance(aa,list) else [aa]
                al=sorted(aa+q['suggestedAnswer'],key=lambda a:a['position'])
                L='ABCDEF'
                out.append(dict(src='safari',dom=None,q=q['text'],options={L[k]:a['text'] for k,a in enumerate(al)},ans=[L[al.index(a)] for a in aa],ex='\n'.join(f"{L[k]}. {a.get('comment',{}).get('text','')}" for k,a in enumerate(al))))
json.dump(out,open('raw.json','w'),ensure_ascii=False,indent=1)
print(collections.Counter(x['src'] for x in out),collections.Counter((x['src'],len(x['ans'])) for x in out),collections.Counter((x['src'],len(x['options'])) for x in out),collections.Counter(x['dom'] for x in out))
print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__+str(len(v))) for k,v in d.items()})
k=[k for k,v in d.items() if isinstance(v,list)]
for a in k: print(a,json.dumps(d[a][:2],ensure_ascii=False)[:3500])
