'use strict';
// GitHub portfolio transport: losslessly reassemble the original large assets.
// The original simulation, records, and calculations are unchanged.
async function decodeCampaignAsset(stem,count){
 const parts=await Promise.all(Array.from({length:count},(_,i)=>fetch(stem+'-'+i+'.b64').then(r=>{if(!r.ok)throw Error('Missing asset '+stem+' '+i);return r.text()})));
 const bytes=Uint8Array.from(atob(parts.join('').replace(/\s/g,'')),c=>c.charCodeAt(0));
 return await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}
(async()=>{
 try{
  const content=await decodeCampaignAsset('campaign-code',5);
  let script=document.createElement('script');script.textContent=new TextDecoder().decode(content);document.body.append(script);
  let v2=document.createElement('script');v2.src='v2.js';document.body.append(v2);
 }catch(err){const msg=document.createElement('p');msg.textContent='Campaign modules could not load. Please reload with a current browser. '+err.message;document.querySelector('main').prepend(msg);}
})();
document.getElementById('campaign-download').addEventListener('click',async e=>{
 e.preventDefault();const a=e.currentTarget;let old=a.textContent;a.textContent='Preparing original CSV…';
 try{const bytes=await decodeCampaignAsset('campaign-csv',5);let dl=document.createElement('a');dl.href=URL.createObjectURL(new Blob([bytes],{type:'text/csv'}));dl.download='campaign_records.csv';dl.click();setTimeout(()=>URL.revokeObjectURL(dl.href),1000);}
 catch(err){alert('Could not reconstruct dataset: '+err.message)}finally{a.textContent=old}
});
