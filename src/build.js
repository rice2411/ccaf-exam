const fs=require('fs');const d=require('./exam.json');
const scVi=require('./vi/scenarios.json');const sc={};
for(const k in d.scenarios)sc[k]={en:d.scenarios[k],vi:scVi[k]};
let miss=0;
for(let i=1;i<=10;i++){let vi=[];try{vi=JSON.parse(fs.readFileSync(`vi/set${i}.json`,'utf8'))}catch(e){}
  const m=Object.fromEntries(vi.map(x=>[x.id,x]));
  d.questions.filter(q=>q.set==='Đề '+i).forEach(q=>{const v=m[q.id];if(v&&v.q&&Object.keys(v.options).join()===Object.keys(q.options).join())q.vi={q:v.q,options:v.options};else miss++})}
const data={questions:d.questions.map(({id,set,section,task,scenario,q,options,answer,explain,vi})=>({id,set,section,task,scenario,q,options,answer,explain,vi})),scenarios:sc};
const esc=x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
// câu tiếng Anh trong đề (câu hỏi + đáp án) để đếm và lấy ví dụ
const sents=[];d.questions.forEach(q=>[q.q,...Object.values(q.options)].forEach(t=>t.split(/(?<=[.?!])\s+(?=[A-Z"(])/).forEach(x=>sents.push(x.trim()))));
const corpus=sents.join('\n');
const ORDER=['Mẫu câu hỏi','Từ quen nghĩa lạ','Cụm từ & phrasal verb','Từ nối & cấu trúc câu','Động từ','Danh từ','Tính từ','Trạng từ','Từ nối & giới từ'];
const seen=new Set();const raw=[];
['vocab/p.json','vocab/w1.json','vocab/w2.json'].forEach(f=>{if(fs.existsSync(f))JSON.parse(fs.readFileSync(f,'utf8')).forEach(e=>raw.push(e))});
const gloss=raw.map(([c,t,ipa,pos,v,n,f])=>{
  f=[...new Set([t,...(f||[])].map(x=>String(x).trim()).filter(x=>x&&!/^\W/.test(x)))];
  const res=f.map(x=>new RegExp('(?<![\\w\\-])'+esc(x).replace(/\s+/g,'\\s+')+'(?![\\w\\-])','i'));
  const k=f.reduce((a,x)=>a+(corpus.match(new RegExp('(?<![\\w\\-])'+esc(x).replace(/\s+/g,'\\s+')+'(?![\\w\\-])','gi'))||[]).length,0);
  let ex=sents.filter(s=>res.some(r=>r.test(s))).sort((a,b)=>Math.abs(a.length-110)-Math.abs(b.length-110))[0]||'';
  if(ex.length>260)ex=ex.slice(0,257)+'…';
  return {c,t,ipa,pos,v,n,f,k,ex}}).filter(g=>{const fs_=g.f.map(x=>x.toLowerCase());if(g.k<1||fs_.every(x=>seen.has(x))||seen.has(g.t.toLowerCase()))return false;g.f=g.f.filter(x=>!seen.has(x.toLowerCase()));fs_.forEach(x=>seen.add(x));seen.add(g.t.toLowerCase());return g.f.length>0})
  .sort((a,b)=>(ORDER.indexOf(a.c)-ORDER.indexOf(b.c))||b.k-a.k);
const out=fs.readFileSync('template.html','utf8').replace('/*GLOSS*/',()=>JSON.stringify(gloss)).replace('/*DATA*/',()=>JSON.stringify(data).replace(/<\//g,'<\\/'));
fs.writeFileSync(process.env.HOME+'/ccaf-exam/index.html',out);const cc={};gloss.forEach(g=>cc[g.c]=(cc[g.c]||0)+1);console.log('gloss',gloss.length,cc,'dropped',raw.length-gloss.length);console.log('missing vi:',miss,'size',out.length);
