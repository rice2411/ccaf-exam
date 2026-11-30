const fs=require('fs');const d=require('./exam.json');
const scVi=require('./vi/scenarios.json');const sc={};
for(const k in d.scenarios)sc[k]={en:d.scenarios[k],vi:scVi[k]};
let miss=0;
for(let i=1;i<=10;i++){let vi=[];try{vi=JSON.parse(fs.readFileSync(`vi/set${i}.json`,'utf8'))}catch(e){}
  const m=Object.fromEntries(vi.map(x=>[x.id,x]));
  d.questions.filter(q=>q.set==='Đề '+i).forEach(q=>{const v=m[q.id];if(v&&v.q&&Object.keys(v.options).join()===Object.keys(q.options).join())q.vi={q:v.q,options:v.options};else miss++})}
const data={questions:d.questions.map(({id,set,section,task,scenario,q,options,answer,explain,vi})=>({id,set,section,task,scenario,q,options,answer,explain,vi})),scenarios:sc};
const corpus=d.questions.map(q=>[q.q,...Object.values(q.options),q.explain,q.vi?q.vi.q:'',...(q.vi?Object.values(q.vi.options):[])].join('\n')).join('\n');
const esc=x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
const gloss=require('./glossary.json').map(([c,t,v,n])=>{
  const f=[];t.split(' / ').forEach(p=>{const m=p.match(/^(.*?)\s*\((.*)\)$/);if(m){f.push(m[1],m[2])}else f.push(p)});
  const k=f.reduce((a,x)=>a+(corpus.match(new RegExp('(?<![\\w\\-])'+esc(x)+'(?![\\w\\-])','gi'))||[]).length,0);
  return {c,t,v,n,f,k}}).filter(g=>g.k>=2).sort((a,b)=>b.k-a.k);
const out=fs.readFileSync('template.html','utf8').replace('/*GLOSS*/',()=>JSON.stringify(gloss)).replace('/*DATA*/',()=>JSON.stringify(data).replace(/<\//g,'<\\/'));
fs.writeFileSync(process.env.HOME+'/ccaf-exam/index.html',out);console.log('gloss',gloss.length,gloss.slice(0,12).map(g=>g.t+':'+g.k).join(' '),gloss.filter(g=>!g.k).map(g=>g.t));console.log('missing vi:',miss,'size',out.length);
