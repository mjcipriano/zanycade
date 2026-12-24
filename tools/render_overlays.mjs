#!/usr/bin/env node
// Rasterize native SVG overlay compositions without loading or changing RetroArch.
// Usage: node tools/render_overlays.mjs BUILD_DIRECTORY CHROMIUM_EXECUTABLE
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import {spawn} from 'node:child_process';
const [dir,chrome]=process.argv.slice(2);
if(!dir||!chrome)throw Error('Supply build directory and Chromium executable');
const profile=fs.mkdtempSync(path.join(os.tmpdir(),'zanycade-render-'));
const proc=spawn(chrome,['--headless','--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--remote-debugging-address=127.0.0.1','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:['ignore','ignore','pipe']});
let ws;
try{
 const endpoint=await new Promise((resolve,reject)=>{let log='';const timeout=setTimeout(()=>reject(Error('Browser timeout')),15000);proc.stderr.on('data',d=>{log+=d;const m=log.match(/DevTools listening on (ws:\/\/\S+)/);if(m){clearTimeout(timeout);resolve(m[1]);}});proc.on('error',reject);});
 ws=new WebSocket(endpoint);await new Promise(r=>ws.addEventListener('open',r,{once:true}));
 let seq=0;const pending=new Map();
 ws.addEventListener('message',e=>{const m=JSON.parse(e.data);if(m.id){const p=pending.get(m.id);if(!p)return;pending.delete(m.id);m.error?p.reject(m.error):p.resolve(m.result);}});
 function call(method,params={},sessionId){return new Promise((resolve,reject)=>{const id=++seq;const timer=setTimeout(()=>{pending.delete(id);reject(Error('Browser did not answer: '+method));},45000);pending.set(id,{resolve:v=>{clearTimeout(timer);resolve(v);},reject:e=>{clearTimeout(timer);reject(e);}});ws.send(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})}));});}
 async function openTab(){const {targetId}=await call('Target.createTarget',{url:'about:blank'});return (await call('Target.attachToTarget',{targetId,flatten:true})).sessionId;}
 let sessionId=await openTab();
 for(const f of fs.readdirSync(dir).filter(x=>/-(play|help|sidebar)\.svg$/.test(x))){
  const output=path.join(dir,f.replace('.svg','.png'));if(fs.existsSync(output))throw Error('Refusing to overwrite '+output);
  const data=fs.readFileSync(path.join(dir,f)).toString('base64');
  let result;
  for(let attempt=1;;attempt++){try{result=await call('Runtime.evaluate',{expression:`(async()=>{const im=new Image();im.src='data:image/svg+xml;base64,${data}';await im.decode();const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;c.getContext('2d').drawImage(im,0,0);globalThis.png=c.toDataURL('image/png').split(',')[1];return globalThis.png.length})()`,awaitPromise:true,returnByValue:true},sessionId);break;}catch(e){if(attempt===3)throw e;console.log(f+': retrying in a new tab');sessionId=await openTab();}}
  if(result.exceptionDetails)throw Error(JSON.stringify(result.exceptionDetails));
  // A detailed bezel exceeds the 4 MB limit for one browser message, so read the picture in parts.
  let png='';for(let at=0;at<result.result.value;at+=1000000)png+=(await call('Runtime.evaluate',{expression:`globalThis.png.slice(${at},${at+1000000})`,returnByValue:true},sessionId)).result.value;
  if(png.length!==result.result.value)throw Error('Incomplete picture: '+f);
  fs.writeFileSync(output,Buffer.from(png,'base64'));console.log(f+' -> PNG');
 }
 await call('Page.enable',{},sessionId);
 await call('Emulation.setDeviceMetricsOverride',{width:1280,height:1000,deviceScaleFactor:1,mobile:false},sessionId);
 await call('Page.navigate',{url:'file://'+path.resolve(dir,'index.html')},sessionId);
 await new Promise(r=>setTimeout(r,500));
 const check=await call('Runtime.evaluate',{expression:`(async()=>{document.querySelector('#toggle').click();await document.querySelector('#preview').decode();return document.querySelector('#preview').src.endsWith('-help.png')})()`,awaitPromise:true,returnByValue:true},sessionId);
 if(!check.result.value)throw Error('Preview toggle failed');
 fs.writeFileSync(path.join(dir,'preview.png'),Buffer.from((await call('Page.captureScreenshot',{},sessionId)).data,'base64'));
 await call('Browser.close');
}finally{ws?.close();proc.kill();await new Promise(r=>proc.exitCode!==null?r():proc.once('exit',r));for(let i=0;;i++){try{fs.rmSync(profile,{recursive:true,force:true,maxRetries:10,retryDelay:100});break;}catch(e){/* the browser can still be writing its profile */if(i>20){console.error('Left temporary profile '+profile);break;}await new Promise(r=>setTimeout(r,250));}}}
