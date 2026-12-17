// Node-only checks of the embedded dataset, rendering and interaction logic.
// A lightweight document stub checks behavior, not browser layout.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(require('path').join(__dirname,'../index.html'),'utf8');
const data=html.match(/<script id="lab-data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const code=html.match(/<\/script><script>([\s\S]*?)<\/script>/)[1];
const nodes={};let saved={},downloads=[];
const ctx=vm.createContext({document:{getElementById(id){return nodes[id]??=(id==='lab-data'?{textContent:data}:{innerHTML:'',textContent:''})},createElement(){return {click(){downloads.push(this.download)}}}},localStorage:{getItem:k=>saved[k],setItem:(k,v)=>saved[k]=v,removeItem:k=>delete saved[k]},window:{scrollTo(){}},URL:{createObjectURL(){return 'blob:test'},revokeObjectURL(){}},Blob,Intl,setTimeout:()=>{},console});
vm.runInContext(code,ctx);
const run=s=>vm.runInContext(s,ctx);
assert(nodes.content.innerHTML.includes('46%'));
for(let i=0;i<18;i++){run('go('+i+')');assert(nodes.content.innerHTML.includes('<h1'))}
run("filterStream='Registry operations';filterStatus='All';go(3)");assert(nodes.content.innerHTML.includes('Showing 40 of 240'));
run("exportTasks()");assert.equal(downloads.at(-1),'synthetic_workstreams_filtered.csv');
run("commentGroup='Registries';go(4)");assert(nodes.content.innerHTML.includes('<b>100</b> submissions selected'));
run("go(5);cap=1000;contingency=30;calculate()");assert(nodes.costResults.innerHTML.includes('Above cap'));assert.equal(nodes.contVal.textContent,'30%');
run("weights=[0,0,0,0];calculate()");assert(nodes.ranking.innerHTML.includes('positive weight'));
run("go(6);choose(0,0)");assert(nodes.decisionScore.textContent.includes('1/35'));run("resetDecisions()");assert(nodes.decisionScore.textContent.includes('0/35'));
run('go(7);exportBrief()');assert.equal(downloads.at(-1),'illustrative_executive_brief.md');
run('exportDoc(0)');assert.equal(downloads.at(-1),'implementation_charter.md');
run("recPhase='Phase 2';go(8)");assert.equal(run('recRows().length'),14);
run("criticalOnly=true;go(9)");assert.equal(run('T.filter(t=>t.critical).length'),12);
run("scenarioCapacity='0.8';go(11)");assert.equal(run('D.scenarios.filter(r=>String(r.capacity)===scenarioCapacity).length'),9);
run("aiReviewed[0]=true;go(15)");assert(nodes.content.innerHTML.includes('1 /'));
run("gateState[0]=true;go(16)");assert(nodes.content.innerHTML.includes('1 of'));
assert.equal(JSON.parse(data).sources.length,36);assert.equal(JSON.parse(data).scenarios.length,27);assert.equal(run('cases.length'),35);
assert.equal(JSON.parse(data).tasks.length,240);assert.equal(JSON.parse(data).comments.length,600);
console.log('PASS: all 18 screens render in DOM stub; KPIs; task filter; consultation filter; budget and zero-weight handling; decision score/reset; CSV and briefing download calls; data count.');
