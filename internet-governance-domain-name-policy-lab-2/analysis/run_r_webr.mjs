import {WebR} from 'webr';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(process.argv[2]||path.join(path.dirname(fileURLToPath(import.meta.url)),'..'));
const webR=new WebR();
await webR.init();
try{
 await webR.FS.mkdir('/data');
 for(const name of ['workstreams.csv','consultation.csv','sources.csv','recommendations.csv','scenarios.csv']){
   await webR.FS.writeFile('/data/'+name,new Uint8Array(await fs.readFile(path.join(root,'data',name))));
 }
 await webR.evalRVoid('setwd("/")');
 const shelter=await new webR.Shelter();
 try{
  const res=await shelter.captureR('cat(R.version.string, "\\n");\n'+await fs.readFile(path.join(root,'analysis/validate.R'),'utf8'),{captureStreams:true, captureConditions:true});
  for(const o of res.output){if(o.type==='stdout'||o.type==='stderr')console.log(o.data);else console.log(o.type,o.data)}
  const bytes=await webR.FS.readFile('/data/r_replication_summary.csv');
  await fs.writeFile(path.join(root,'data/r_replication_summary.csv'),bytes);
 }finally{await shelter.purge();}
} finally {await webR.close();}
