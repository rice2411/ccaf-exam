import re,json,html,collections,os
L='ABCDEFG'
SEC={1:"Agents and Workflows",2:"Applications and Integration",3:"Claude Code",4:"Eval, Testing, and Debugging",5:"Model Selection and Optimization",6:"Prompt and Context Engineering",7:"Security and Safety",8:"Tools and MCP"}
URL={'timo':'https://www.timolabs.dev/mock-exams/ccdv-f','szymon':'https://szymonpaluch.com/claude-certified-developer-practice-exam','safari':'https://www.certsafari.com/anthropic/claude-developer-foundations-after-december-7/practice-questions'}
unt=lambda s:html.unescape(re.sub(r'</?code>','`',s)).strip()
raw=[dict(x,task=str(x['dom'])) for x in json.load(open('raw.json')) if x['src']=='timo']
sz=json.load(open('sz.json'))
for q in sz['questions']:
    a=q['answer'];a=a if isinstance(a,list) else [a]
    raw.append(dict(src='szymon',dom=q['domain'],task=q['task'],q=unt(q['stem']),options={L[i]:unt(o) for i,o in enumerate(q['options'])},ans=[L[i] for i in a],ex=unt(q['explanation'])))
t=open('src1/p3.html').read()
found=[]
def walk(o):
    if isinstance(o,dict):
        if o.get('@type')=='Quiz' and 'hasPart' in o: found.append(o)
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for s in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>',t,re.S): walk(json.loads(s))
vis=re.sub(r'(?s)<script.*?</script>','',t);vis=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',vis)))
heads=[(m.start(),m[1]) for m in re.finditer(r'([1-8]\.\d): [A-Z]',vis)]
norm=lambda s:re.sub(r'\s+',' ',re.sub(r'[`*]','',s))
for q in found[0]['hasPart']:
    aa=q['acceptedAnswer'];aa=aa if isinstance(aa,list) else [aa]
    al=sorted(aa+q['suggestedAnswer'],key=lambda a:a['position'])
    p=norm(vis).find(norm(q['text'])[:60]); hd=[(m.start(),m[1]) for m in re.finditer(r'([1-8]\.\d): [A-Z]',norm(vis)[:p])]
    task=hd[-1][1] if p>0 else None
    raw.append(dict(src='safari',dom=int(task[0]),task=task,q=q['text'],options={L[k]:a['text'] for k,a in enumerate(al)},ans=[L[k] for k,a in enumerate(al) if a in aa],ex='\n'.join(f"{L[k]}. {a['comment']['text']}" for k,a in enumerate(al))))
S={'timo':'Dev 1','szymon':'Dev 2','safari':'Dev 3'}
Q=[]
for i,x in enumerate(raw):
    Q.append({"id":1001+i,"exam":"ccdv","set":S[x['src']],"section":SEC[x['dom']],"task":x['task'],"q":x['q'],"options":x['options'],"answer":x['ans'] if len(x['ans'])>1 else x['ans'][0],"src":URL[x['src']],"ex_en":x['ex']})
json.dump(Q,open('dev_en.json','w'),ensure_ascii=False,indent=1)
C=collections.Counter
print(C(q['set'] for q in Q));print(C((q['set'],q['section'][:12]) for q in Q));print(C((q['set'],len(q['options']),q['answer'] if isinstance(q['answer'],str) else len(q['answer'])) for q in Q))
bad=[q['id'] for q in Q if not q['q'] or not q['ex_en'] or '<' in q['q'] or any(not o for o in q['options'].values()) or (isinstance(q['answer'],list) and not re.search(r'(?i)\b(two|three|2|3)\b',q['q']))]
print('check',bad, 'dups',len(Q)-len({q['q'] for q in Q}))
for b in bad[:6]: print(b,Q[b-1001]['q'][-250:],Q[b-1001]['answer'])
print('chars',sum(len(json.dumps(q)) for q in Q))
os.makedirs('tr',exist_ok=True)
for c in range(7): json.dump([{k:q[k] for k in('id','q','options','answer','ex_en')} for q in Q[c*25:c*25+25]],open(f'tr/in{c+1}.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(Q[140],ensure_ascii=False)[:1500])
