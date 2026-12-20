import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const elems=new Map();
function get(s){if(!elems.has(s)) elems.set(s,{innerHTML:'',textContent:'',value:'',validity:{valid:true},addEventListener:(t,cb)=>{elems.get(s)[t]=cb}});return elems.get(s)}
const context=vm.createContext({window:{scrollTo(){}},document:{querySelector:get,querySelectorAll:()=>[]},console});
vm.runInContext(fs.readFileSync(path.join(root,'data.js'),'utf8'),context);
// Remove only the initial render and exercise real view generation plus calculation code in VM.
let script=fs.readFileSync(path.join(root,'app.js'),'utf8').replace(/render\(\);\s*$/,'');
vm.runInContext(script,context);
const result=vm.runInContext(`(() => {
 const metricNames=['StrokeEvents','IschemicEvents','LVOProxy','EligibilityProxy','AccessibleProxy','Procedures','DeviceUnits','TAMRevenue','SAMRevenue','MarketRevenue','IllustrativeCompanyRevenue','ASP','Share','Access','Adoption'];
 let checked=0;
 for(const row of D.forecast){
   const v=calc(D.scenarios[row.Scenario],row.Year,D.regions[row.Region]);
   for(const k of metricNames){if(Math.abs(row[k]-v[k])>1e-5)throw Error(row.Scenario+' '+row.Year+' '+row.Region+' '+k);checked++}
 }
 const views={}; for(const item of tabs){state.tab=item[0];views[item[0]]=handlers[item[0]]();}
 state.scenario='Expansion';let expansion=overview().includes('858.1M');
 state.region='West';let west=overview().includes('197.4M');
 state.company='Penumbra';let competitor=(competitive().match(/<tbody>[\\s\\S]*?<\\/tbody>/)[0].match(/<tr>/g)||[]).length;
 state.region='All regions';state.segment='Thrombectomy-capable proxy';let segment=(segments().match(/<tbody>[\\s\\S]*?<\\/tbody>/)[0].match(/<tr>/g)||[]).length;
 return {checked,views,expansion,west,competitor,segment}
})()`,context);
assert.equal(result.checked,72*15);
assert.equal(Object.keys(result.views).length,10);
for(const [k,html] of Object.entries(result.views)){assert.ok(html.length>200,k);assert.ok(!html.includes('undefined'),k);for(const m of html.matchAll(/href="((?:data|docs|powerbi)\/[^"]+)"/g)){assert.ok(fs.existsSync(path.join(root,m[1])),m[1])}}
assert.equal(result.expansion,true);assert.equal(result.west,true);assert.equal(result.competitor,3);assert.equal(result.segment,24);
console.log('PASS: 1,080 JavaScript/Python forecast value comparisons; all ten view generators; scenario, region, company and segment state transitions; download targets. DOM rendering was not exercised.');
