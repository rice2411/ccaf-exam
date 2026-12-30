import json,re,os,sys
SRC=os.path.expanduser('~/Desktop/rice/Code/Web/ccaf-exam/index.html')
import subprocess
t=subprocess.run(['git','-C',os.path.dirname(SRC),'show','1179f55:index.html'],capture_output=True,check=True).stdout.decode()
assert t==open(SRC).read() or '--force' in sys.argv,'index.html đã đổi'
L=t.split('\n');assert L[211].startswith('const DATA')
D1,D2=L[211],L[212];L[211],L[212]='@@D1@@','@@D2@@';t='\n'.join(L)
def r(a,b,n=1):
    global t
    c=t.count(a);assert c==n,(c,a[:90]);t=t.replace(a,b)
# --- dữ liệu dev
en=json.load(open('dev_en.json'));vi={}
for i in range(1,8):
    p=f'tr/out{i}.json'
    if os.path.exists(p):
        for x in json.load(open(p)):vi[x['id']]=x
dev=[]
for q in en:
    v=vi.get(q['id']);e={k:q[k] for k in q if k!='ex_en'}
    e['explain']=v['explain'] if v else q['ex_en']
    if v:e['vi']={'q':v['q'],'options':v['options']}
    dev.append(e)
print('dịch',len(vi),'/',len(en))
js=json.dumps(dev,ensure_ascii=False,separators=(',',':')).replace('</','<\\/').replace('\u2028',' ')
# --- lõi
r("const byId = Object",r'''/* ---------- 2 KỲ THI: CCA-F (Đề n) và CCDV-F (Dev n) ---------- */
const EXAMS={
 ccaf:{code:'CCA‑F',tab:'CCA-F · Architect',h:'Claude Certified Architect<br>— Foundations',pre:'Đề ',rnd:60,
  sub:'10 đề × 60 câu · dịch tiếng Việt · giải thích tiếng Việt',
  note:'≥48/60 (80%) và không domain nào dưới 70% → đủ tự tin đăng ký thi. Đề thật CCA-F: 60 câu · 120 phút · đậu <b>720/1000</b> (≈<b>44/60 câu đúng, ~72%</b> — web quy đổi tỉ lệ thẳng; đề thật có thể quy đổi khác). Nguồn đề: nguyenchau.dev.'},
 ccdv:{code:'CCDV‑F',tab:'CCDV-F · Developer',h:'Claude Certified Developer<br>— Foundations',pre:'Dev ',rnd:70,
  sub:'3 đề · 175 câu theo bản thi từ 07/12/2026 · dịch + giải thích tiếng Việt',
  note:'≥80% và không domain nào dưới 70% → đủ tự tin đăng ký thi. Đề thật CCDV-F: 70 câu (60 câu tính điểm) · 120 phút · 8 domain · đậu <b>720/1000</b> (web quy đổi tỉ lệ thẳng ≈<b>51/70 câu</b>; đề thật có thể quy đổi khác). Đề không chính thức — nguồn: <a href="https://www.timolabs.dev/mock-exams/ccdv-f" target="_blank" rel="noopener">Timo Labs</a> (Dev 1), <a href="https://szymonpaluch.com/claude-certified-developer-practice-exam" target="_blank" rel="noopener">Szymon Paluch</a> (Dev 2), <a href="https://www.certsafari.com/anthropic/claude-developer-foundations-after-december-7/practice-questions" target="_blank" rel="noopener">CertSafari</a> (Dev 3, 35 câu mẫu).'}};
const exOf=q=>q.exam||'ccaf';
let EX=LS.get('exam','ccaf');if(!EXAMS[EX])EX='ccaf';
const pool=()=>DATA.questions.filter(q=>exOf(q)===EX);
const mine=ids=>ids.filter(id=>byId[id]&&exOf(byId[id])===EX);
for(const k in EXAMS){const E=EXAMS[k],qs=DATA.questions.filter(q=>exOf(q)===k);E.sets={};qs.forEach(q=>E.sets[q.set]=(E.sets[q.set]||0)+1);E.D=[...new Set(qs.slice().sort((a,b)=>a.task[0]-b.task[0]).map(q=>q.section))]}
const setSize=name=>EXAMS.ccaf.sets[name]||EXAMS.ccdv.sets[name]||60;
function setExam(x){EX=x;LS.set('exam',x);home()}
const byId = Object''')
r('"Context & Reliability":"Context & Độ tin cậy"};','"Context & Reliability":"Context & Độ tin cậy","Agents and Workflows":"Agent & Workflow","Applications and Integration":"Ứng dụng & Tích hợp","Claude Code":"Claude Code","Eval, Testing, and Debugging":"Eval, Test & Debug","Model Selection and Optimization":"Model & Tối ưu","Prompt and Context Engineering":"Prompt & Context","Security and Safety":"Bảo mật & An toàn","Tools and MCP":"Tool & MCP"};')
r('"Context & Reliability":9};','"Context & Reliability":9};\nconst QUOTA_DEV={"Agents and Workflows":12,"Applications and Integration":14,"Claude Code":6,"Eval, Testing, and Debugging":7,"Model Selection and Optimization":8,"Prompt and Context Engineering":10,"Security and Safety":6,"Tools and MCP":7};')
r("const fmt = s => esc(s)","const fmt = s => String(s).split(/\\n*```\\w*\\n([\\s\\S]*?)\\n?```\\n*/).map((p,i)=>i%2?'<pre class=\"cb\">'+esc(p)+'</pre>':fmt1(p)).join('');\nconst fmt1 = s => esc(s)")
# --- trang chủ
r("$('#title').textContent='Luyện thi CCA-F';$('#homeBtn').textContent='CCA‑F';","const E=EXAMS[EX],dev=EX==='ccdv',names=Object.keys(E.sets);$('#title').textContent='Luyện thi '+E.code;$('#homeBtn').textContent=E.code;")
r("const best=LS.get('best',{}), wrong=LS.get('wrong',[]), flags=LS.get('flags',[]);\n  const saved","const best=LS.get('best',{}), wrong=mine(LS.get('wrong',[])), flags=mine(LS.get('flags',[]));\n  const saved")
r("const doneSets=Object.keys(best).length, avg=doneSets?Math.round(Object.values(best).reduce((x,y)=>x+y,0)/doneSets/0.6):0;","const dn=names.filter(k=>best[k]),doneSets=dn.length,avg=doneSets?Math.round(100*dn.reduce((x,k)=>x+best[k]/E.sets[k],0)/doneSets):0;")
r("let h=`<div class=\"card hero\"><h2>Claude Certified Architect<br>— Foundations</h2>\n   <p>10 đề × 60 câu · dịch tiếng Việt · giải thích tiếng Việt</p>","let h=`<div class=\"seg exseg\">${Object.keys(EXAMS).map(k=>`<button class=\"${k===EX?'on':''}\" onclick=\"setExam('${k}')\">${EXAMS[k].tab}</button>`).join('')}</div><div class=\"card hero\"><h2>${E.h}</h2>\n   <p>${E.sub}</p>")
r("${doneSets}/10","${doneSets}/${names.length}")
i=t.index("  for(let i=1;i<=10;i++){const b=best");j=t.index('\n',i)
t=t[:i]+r'''  names.forEach(nm=>{const N=E.sets[nm],b=best[nm],ok=b&&scaled(b,N)>=PASS,ws=wrong.filter(id=>byId[id].set===nm).length;h+=`<div role="button" tabindex="0" class="set ${b?'done':''}" onclick="setPage('${nm}')">${b?`<span class="pf ${ok?'pass':'fail'}">${ok?'ĐẬU':'TRƯỢT'}</span>`:''}<b>${nm}</b><small>${b?`Cao nhất ${b}/${N}`:N+' câu'}</small><div class="bar2"><i style="width:${b?100*b/N:0}%"></i></div>${b&&ws?`<span class="redo" onclick="event.stopPropagation();startList('${nm} · câu sai',LS.get('wrong',[]).filter(id=>byId[id]&&byId[id].set==='${nm}'))">↺ ${ws} câu sai</span>`:''}</div>`});'''+t[j:]
i=t.index('  <button class="btn" onclick="startHintSet()">');j=t.index('  <button class="btn" onclick="startRandom()">')
t=t[:i]+"  ${dev?'':`"+t[i:j].strip()+"`}\n"+t[j:]
r("Rút ngẫu nhiên 60 câu","Rút ngẫu nhiên ${E.rnd} câu")
r("startList('Ôn câu sai',LS.get('wrong',[]))","startList('Ôn câu sai',mine(LS.get('wrong',[])))")
r("startList('Câu đã đánh dấu',LS.get('flags',[]))","startList('Câu đã đánh dấu',mine(LS.get('flags',[])))")
i=t.index("🎯 Mốc tự đánh giá: ");j=t.index("Nguồn đề: nguyenchau.dev.\n",i)+len("Nguồn đề: nguyenchau.dev.")
t=t[:i]+"🎯 Mốc tự đánh giá: ${E.note}"+t[j:]
r("Xoá toàn bộ tiến độ đã lưu (cả trên GitHub)?","Xoá toàn bộ tiến độ của CẢ HAI kỳ thi CCA-F và CCDV-F (cả trên GitHub)?")
# --- bắt đầu / nộp
r("function startSet(n){const name='Đề '+n,ids","function startSet(name){const ids")
r("  const scen=shuffle([1,2,3,4,5,6])","  if(EX==='ccdv'){let ids=[];for(const d in QUOTA_DEV)ids=ids.concat(shuffle(pool().filter(q=>q.section===d)).slice(0,QUOTA_DEV[d]).map(q=>q.id));return begin('Dev ngẫu nhiên',shuffle(ids))}\n  const scen=shuffle([1,2,3,4,5,6])")
r("if(/^Đề \\d+$/.test(S.name))","if(/^(Đề|Dev) \\d+$/.test(S.name))")
r("/^Đề (\\d+|ngẫu nhiên)$/.test(x.name)","/^(Đề|Dev) (\\d+|ngẫu nhiên)$/.test(x.name)")
r("""<details class="scen"><summary>Scenario ${q.scenario}: ${esc(lang==='en'?sc.en.title:sc.vi.title)}</summary>${T(sc.vi.context,sc.en.context)}</details>""","""${sc?`<details class="scen"><summary>Scenario ${q.scenario}: ${esc(lang==='en'?sc.en.title:sc.vi.title)}</summary>${T(sc.vi.context,sc.en.context)}</details>`:''}""")
#r("""<div class="q">${T(q.vi&&q.vi.q,q.q)}</div>${hintBox(id)}""","""<div class="q${/\\n/.test(q.q)&&/ {3}/.test(q.q)?' pre':''}">${T(q.vi&&q.vi.q,q.q)}</div>${hintBox(id)}""".replace('\\\\','\\'))
r("<div>${esc(t.d)}</div></div>`).join('')}</div>`;\n  }\n  h+=`</div>`+tipPanel","<div>${esc(t.d)}</div></div>`).join('')}${q.src?`<div class=\"mute\" style=\"font-size:12.5px;margin-top:8px\">Nguồn: <a href=\"${esc(q.src)}\" target=\"_blank\" rel=\"noopener\">${esc(new URL(q.src).hostname.replace('www.',''))} ↗</a></div>`:''}</div>`;\n  }\n  h+=`</div>`+tipPanel")
# --- mẹo: thần chú / TIPS chỉ thuộc CCA-F
r("function chantHtml(cur){const SEC={};DATA.questions.forEach(q=>SEC","function chantHtml(cur,dev){const SEC={};DATA.questions.forEach(q=>exOf(q)==='ccaf'&&(SEC")
r("SEC[q.task[0]]=q.section);\n  const top","SEC[q.task[0]]=q.section));\n  const top")
r("  const ds=['1','2','3','4','5'].sort","  if(dev)return top;\n  const ds=['1','2','3','4','5'].sort")
r("const body=chantHtml(q.task[0]);","const body=chantHtml(q.task[0],exOf(q)==='ccdv');")
r("function tipsFor(q){","function tipsFor(q){if(exOf(q)!=='ccaf')return [];")
r("DATA.questions.filter(q=>r.test(","DATA.questions.filter(q=>exOf(q)==='ccaf'&&r.test(")
r("  DATA.questions.forEach(q=>SEC[q.task[0]]=q.section);\n  const chips","  DATA.questions.forEach(q=>{if(exOf(q)==='ccaf')SEC[q.task[0]]=q.section});\n  const chips")
r("const wrong=new Set(LS.get('wrong',[]))","const wrong=new Set(mine(LS.get('wrong',[])))")
r("$('#hintBtn').classList.remove('hide');$('#hintBtn')","$('#hintBtn').classList.toggle('hide',exOf(q)==='ccdv');$('#hintBtn')")
# --- phân tích
r("x=>x.dom&&isAttempt(x)), wrong=LS.get('wrong',[]).filter(id=>byId[id]), best=LS.get('best',{});\n  const D=Object.keys(DOMAIN_VI)","x=>x.dom&&isAttempt(x)&&x.name.startsWith(EXAMS[EX].pre)), wrong=mine(LS.get('wrong',[])), best=LS.get('best',{});\n  const D=EXAMS[EX].D")
r("const old=Object.keys(best).filter(k=>!","const old=Object.keys(best).filter(k=>EXAMS[EX].sets[k]&&!")
r("cao nhất ${best[k]}/60","cao nhất ${best[k]}/${setSize(k)}")
r("$('#title').textContent='Phân tích kết quả'","$('#title').textContent='Phân tích '+EXAMS[EX].code")
# --- trang từng đề
r("function setPage(n){\n  const name='Đề '+n, hs","function setPage(name){\n  const N=setSize(name), hs")
r("return startSet(n);","return startSet(name);")
r("scaled(best,60)","scaled(best,N)");r("Cao nhất ${best}/60","Cao nhất ${best}/${N}")
r('onclick="startSet(${n})"','''onclick="startSet('${name}')"''')
# --- vỏ
r("<title>Luyện thi CCA-F — 600 câu song ngữ</title>",'<title>Luyện thi CCA-F & CCDV-F — song ngữ</title>\n<meta name="robots" content="noindex">')
i=t.index("</style>\n</head>");t=t[:i]+".exseg{display:flex;margin-bottom:12px}.exseg button{flex:1;padding:10px 6px}.cb{white-space:pre;overflow-x:auto;font:12.5px/1.45 ui-monospace,Menlo,monospace;background:#0f172a;color:#e2e8f0;border-radius:10px;padding:10px 12px;margin:8px 0}\n"+t[i:]
t=t.replace('@@D1@@',D1).replace('@@D2@@','DATA.questions.push(...'+js+');\n'+D2)
open('web/index.html','w').write(t)
