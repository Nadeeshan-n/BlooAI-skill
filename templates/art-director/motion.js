const clips=[
 {id:'agent-feedback',caption:'An observation can inform the next plan.',scenes:[{title:'How agents use feedback',line:'A tool returns an observation',kind:'loop',frames:120,cue:54},{title:'The next decision',line:'The observation informs the next plan',kind:'assembly',frames:120,cue:54}]},
 {id:'tech-desk',caption:'Editorial footage study. Add a cleared photograph or clip.',scenes:[{title:'Inside the technology',line:'Authorized media required for this study',kind:'media',frames:150,cue:20}]},
 {id:'model-comparison',caption:'Hypothetical illustration. Scores do not establish a ranking across tasks.',scenes:[{title:'Comparing model scores',line:'Task A · fictional scores out of 100',kind:'bars',values:[72,57],frames:150,cue:65},{title:'Change the task',line:'Task B · fictional scores out of 100',kind:'bars',values:[49,81],frames:150,cue:65}]}
];
const fps=30;
const total=p=>p.scenes.reduce((a,s)=>a+s.frames,0);
function locate(p,f){let start=0;for(const s of p.scenes){if(f<start+s.frames)return {s,t:f-start};start+=s.frames}return {s:p.scenes.at(-1),t:0}}
function verify(p){
 if(!p||!/^[-a-z0-9]+$/.test(p.id)||typeof p.caption!=='string'||!Array.isArray(p.scenes)||p.scenes.length<1||p.scenes.length>20)throw Error('Invalid project');
 for(const s of p.scenes){
  if(!Number.isInteger(s.frames)||s.frames<30||s.frames>1800||!Number.isInteger(s.cue)||s.cue<0||s.cue>=s.frames||typeof s.title!=='string'||typeof s.line!=='string'||s.title.length>180||s.line.length>240||!['loop','assembly','media','bars'].includes(s.kind))throw Error('Invalid scene');
  if(s.kind==='bars'&&(!Array.isArray(s.values)||s.values.length!==2||s.values.some(v=>!Number.isFinite(v)||v<0||v>100)))throw Error('Invalid chart');
 }return p;
}
function samples(){return Float32Array.from({length:5760},(_,i)=>.18*Math.exp(-i/850)*Math.sin(2*Math.PI*(630-i*.018)*i/48000))}
function wav(){const data=samples(),b=new ArrayBuffer(44+data.length*2),v=new DataView(b);
 const ascii=(o,t)=>[...t].forEach((c,i)=>v.setUint8(o+i,c.charCodeAt(0)));
 ascii(0,'RIFF');v.setUint32(4,b.byteLength-8,true);ascii(8,'WAVE');ascii(12,'fmt ');v.setUint32(16,16,true);
 v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,48000,true);v.setUint32(28,96000,true);
 v.setUint16(32,2,true);v.setUint16(34,16,true);ascii(36,'data');v.setUint32(40,data.length*2,true);
 data.forEach((s,i)=>v.setInt16(44+2*i,Math.round(s*32767),true));return b}
const $=id=>document.getElementById(id),canvas=$('view'),g=canvas.getContext('2d');
let project=structuredClone(clips[0]),frame=0,playing=false,busy=false,media=null,mediaUrl='',audio;
const palette=['#202428','#F0EFE8','#526FCA','#C4CBE1','#FFFFFF'];
function download(data,name,type){const u=URL.createObjectURL(new Blob([data],{type})),a=document.createElement('a');a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),2000)}
function draw(f){
 const {s,t}=locate(project,f),w=canvas.width,h=canvas.height,a=Math.min(1,t/46),e=1-(1-a)**3;
 g.fillStyle=palette[1];g.fillRect(0,0,w,h);
 g.fillStyle=palette[0];g.font='500 '+w*.023+'px "Space Grotesk", sans-serif';g.fillText('BLOO / MOTION STUDIES',w*.09,h*.11);
 g.font='700 '+w*.067+'px Outfit, sans-serif';g.fillText(s.title,w*.09,h*.23,w*.82);
 g.font='400 '+w*.033+'px "DM Sans", sans-serif';g.fillText(s.line,w*.09,h*.32,w*.82);
 if(s.kind==='media'){
  if(media){const sw=media.videoWidth||media.naturalWidth,sh=media.videoHeight||media.naturalHeight;if(sw&&sh){const k=Math.min(w*.82/sw,h*.43/sh);g.drawImage(media,(w-sw*k)/2,h*.4,sw*k,sh*k)}}
  else{g.fillStyle=palette[3];g.fillRect(w*.09,h*.42,w*.82,h*.39);g.fillStyle=palette[0];g.fillText('Attach cleared footage or a photograph',w*.14,h*.63,w*.72)}
 }else if(s.kind==='bars'){
  s.values.forEach((v,i)=>{const x=w*.2,y=h*(.51+i*.16);g.fillStyle=palette[3];g.fillRect(x,y,w*.62,h*.037);g.fillStyle=palette[2];g.fillRect(x,y,w*.62*v/100*e,h*.037);g.fillStyle=palette[0];g.fillText(i?'Pine':'Atlas',x,y-h*.017);if(e===1)g.fillText(String(v),w*.84,y+h*.03)});
 }else if(s.kind==='loop'){
  const x=w/2,y=h*.62,r=w*.245;g.strokeStyle=palette[2];g.lineWidth=w*.016;g.beginPath();g.arc(x,y,r,-Math.PI/2,-Math.PI/2+e*Math.PI*1.78);g.stroke();
  const angle=-Math.PI/2+e*Math.PI*1.78;g.fillStyle=palette[0];g.beginPath();g.arc(x+Math.cos(angle)*r,y+Math.sin(angle)*r,w*.034,0,2*Math.PI);g.fill();
 }else{
  const faces=[];
  for(let i=0;i<3;i++){
   const vertices=[[-1,-.11,-1],[1,-.11,-1],[1,.11,-1],[-1,.11,-1],[-1,-.11,1],[1,-.11,1],[1,.11,1],[-1,.11,1]].map(([x,y,z])=>{
    const a=.65,b=.38, X=x*Math.cos(a)+z*Math.sin(a),Z=z*Math.cos(a)-x*Math.sin(a);
    y+=(i-1)*(.25+.87*(1-e));
    return [X,y*Math.cos(b)-Z*Math.sin(b),Z*Math.cos(b)+y*Math.sin(b)];
   });
   [[0,1,2,3],[4,5,6,7],[0,4,7,3],[1,5,6,2],[0,1,5,4],[3,2,6,7]].forEach((ring,j)=>{
    const points=ring.map(k=>vertices[k]);
    faces.push({points,depth:points.reduce((sum,p)=>sum+p[2],0)/4,color:palette[[0,2,3][i]],shade:[.26,.18,.34,.11,.3,0][j]});
   });
  }
  for(const f of faces.sort((a,b)=>a.depth-b.depth)){
   g.beginPath();
   f.points.forEach(([x,y,z],i)=>g[i?'lineTo':'moveTo'](w/2+x*w*.98/(6-z),h*.62-y*w*.98/(6-z)));
   g.closePath();g.fillStyle=f.color;g.fill();g.fillStyle='rgba(32,36,40,'+f.shade+')';g.fill();
  }
 }
 g.fillStyle=palette[0];g.font='500 '+w*.021+'px "DM Sans", sans-serif';g.fillText('EDITORIAL MOTION STUDY',w*.09,h*.92);
}
function sync(){verify(project);$('edit').value=JSON.stringify(project,null,2);$('timeline').max=total(project)-1;seek(0)}
function seek(f){frame=f;$('timeline').value=f;draw(f)}
clips.forEach((p,i)=>$('demo').add(new Option(p.id,i)));
$('demo').onchange=e=>{if(!busy){project=structuredClone(clips[+e.target.value]);sync()}};
$('timeline').oninput=e=>{if(!busy)seek(+e.target.value)};
$('apply').onclick=()=>{if(busy)return;try{project=verify(JSON.parse($('edit').value));sync();$('status').textContent='Timeline applied.'}catch(e){$('status').textContent=e.message}};
$('save').onclick=()=>download(JSON.stringify(project,null,2),project.id+'.json','application/json');
$('wav').onclick=()=>download(wav(),'bloo-precision-tap.wav','audio/wav');
$('media').onchange=async e=>{
 if(busy)return;
 const file=e.target.files[0];if(!file)return;
 if(mediaUrl)URL.revokeObjectURL(mediaUrl);mediaUrl=URL.createObjectURL(file);
 const item=file.type.startsWith('video/')?document.createElement('video'):new Image();
 item.src=mediaUrl;media=item;if(item.tagName==='VIDEO'){item.muted=true;item.loop=true;item.onloadeddata=()=>draw(frame)}else item.onload=()=>draw(frame);
};
function cue(destination){const s=audio.createBufferSource(),data=samples(),buffer=audio.createBuffer(1,data.length,48000);buffer.copyToChannel(data,0);s.buffer=buffer;s.connect(destination);s.start()}
async function play(destination){
 if(playing)throw Error('Playback already active');
 playing=true;
 try{
  if(media?.tagName==='VIDEO'){media.currentTime=0;await media.play()}
  const start=performance.now();let last=-1;
  await new Promise((resolve,reject)=>{
   function step(now){try{
    const next=Math.floor((now-start)*fps/1000);
    if(next>=total(project)){resolve();return}
    if(next!==last){seek(next);for(let i=last+1;i<=next;i++){const {s,t}=locate(project,i);if(t===s.cue)cue(destination)}last=next}
    requestAnimationFrame(step);
   }catch(e){reject(e)}}
   requestAnimationFrame(step);
  });
 }finally{playing=false;if(media?.tagName==='VIDEO')media.pause()}
}
async function run(record){
 if(busy)return;busy=true;let recorder,stream;
 try{
  if(project.scenes.some(s=>s.kind==='media')&&(!media||!$('rights').checked)&&record)throw Error('Attach media and confirm usage rights before export');
  audio??=new AudioContext();await audio.resume();await document.fonts.ready;
  if(!record){await play(audio.destination);return}
  const mime=['video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm'].find(t=>window.MediaRecorder&&MediaRecorder.isTypeSupported(t));
  if(!mime||!canvas.captureStream)throw Error('Browser recording unavailable');
  const destination=audio.createMediaStreamDestination();
  seek(0);stream=canvas.captureStream(fps);destination.stream.getAudioTracks().forEach(t=>stream.addTrack(t));
  const chunks=[];recorder=new MediaRecorder(stream,{mimeType:mime});
  const done=new Promise((resolve,reject)=>{recorder.ondataavailable=e=>{if(e.data.size)chunks.push(e.data)};recorder.onstop=resolve;recorder.onerror=reject});
  recorder.start();await play(destination);recorder.stop();await done;
  if(!chunks.length)throw Error('Empty recording');
  download(new Blob(chunks,{type:mime}),project.id+'.webm',mime);
  $('status').textContent='WebM encoded. Inspect audio, duration and frame rate before delivery.';
 }catch(e){$('status').textContent=e.message||'Recording failed'}finally{if(recorder?.state==='recording')recorder.stop();stream?.getTracks().forEach(t=>t.stop());busy=false}
}
$('play').onclick=()=>run(false);$('export').onclick=()=>run(true);sync();
