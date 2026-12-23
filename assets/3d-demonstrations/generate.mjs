import {mkdir,writeFile} from 'node:fs/promises';
const catalog=[
 ['agents','branching-plan','A decision branches into two candidate paths',[[0,0,0,1.4,.32,1.4,0],[-.8,.55,0,.84,.24,.83,1],[.8,.55,0,.84,.24,.83,1],[0,-.55,0,.9,.24,.9,2]],'blocks'],
 ['agents','tool-coupler','A keyed plug aligns with a tool socket',[[0,0,-.73,1.8,1.3,.52,0],[-.67,0,0,.44,1.3,1.05,1],[.67,0,0,.44,1.3,1.05,1],[0,-.22,1,.74,.55,.98,2]],'blocks'],
 ['agents','return-loop','A curved path returns feedback to the starting point',[1.05,.24,0,5.55,32,1],'sweep'],
 ['video','frame-gate','A single frame creates an opening for the scene',[[0,.66,0,2.1,.23,.45,0],[0,-.66,0,2.1,.23,.45,0],[-.94,0,0,.22,1.13,.45,1],[.94,0,0,.22,1.13,.45,1]],'blocks'],
 ['video','timeline-steps','Successive positions move from low to high',[6,.31,.27,.7],'steps'],
 ['video','morph-ribbon','A swept ribbon changes orientation across its length',[.91,.33,.15,4.1,36,2],'sweep'],
 ['hardware','processor-die','An elevated die connects to surrounding contacts',[[0,0,0,2.1,.24,1.75,0],[0,.24,0,1.06,.25,.94,1],[-.69,.15,0,.16,.09,1.29,2],[.69,.15,0,.16,.09,1.29,2]],'blocks'],
 ['hardware','compute-stack','Separated layers share an assembly axis',[[0,-.67,0,2.1,.2,1.55,0],[0,-.04,0,1.78,.25,1.44,1],[0,.63,0,1.41,.18,1.22,2]],'blocks'],
 ['hardware','parallel-backplane','Multiple lanes feed the same receiving plate',[[0,0,-.58,2.3,.48,.42,0],[-.79,0,.2,.28,.25,1.32,1],[0,0,.2,.28,.25,1.32,1],[.79,0,.2,.28,.25,1.32,2]],'blocks']
];
const palette=[[32,36,40],[82,111,202],[196,203,225]];
const camera={yaw:35,tilt:68,distance:6};
function build(params,kind){
 const vertices=[],faces=[];
 function box([x,y,z,w,h,d,m]){
  const offset=vertices.length;
  for(const [i,j,k] of [[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]]) vertices.push([x+i*w/2,y+j*h/2,z+k*d/2]);
  for(const ring of [[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]) faces.push({ids:ring.map(i=>i+offset),m});
 }
 if(kind==='blocks')params.forEach(box);
 if(kind==='steps'){
  const [n,step,rise,depth]=params;
  for(let i=0;i<n;i++)box([(i-(n-1)/2)*step,(i-(n-1)/2)*rise,0,step*.82,.23,depth,i%3]);
 }
 if(kind==='sweep'){
  const [radius,width,start,end,n,m]=params;
  for(let i=0;i<=n;i++){
   const t=i/n, a=start+(end-start)*t, twist=m===2?t*3.6:0;
   for(const [u,v] of [[-1,-1],[1,-1],[1,1],[-1,1]]){
    const rr=radius+u*width*Math.cos(twist)+v*.1*Math.sin(twist);
    vertices.push([rr*Math.cos(a),rr*Math.sin(a),u*width*Math.sin(twist)-v*.1*Math.cos(twist)+(m===2?t-.5:0)]);
   }
   if(i)for(let j=0;j<4;j++)faces.push({ids:[(i-1)*4+j,(i-1)*4+(j+1)%4,i*4+(j+1)%4,i*4+j],m});
  }
  faces.push({ids:[3,2,1,0],m},{ids:[0,1,2,3].map(j=>n*4+j),m});
 }
 return {vertices,faces};
}
function render(mesh,name,view=camera){
 const rad=d=>d*Math.PI/180,a=rad(view.yaw),b=rad(view.tilt-90);
 const points=mesh.vertices.map(([x,y,z])=>{
  const X=x*Math.cos(a)+z*Math.sin(a),Z=z*Math.cos(a)-x*Math.sin(a);
  return [X,y*Math.cos(b)-Z*Math.sin(b),y*Math.sin(b)+Z*Math.cos(b)];
 });
 const plane=points.map(([x,y,z])=>[x/(view.distance-z),-y/(view.distance-z)]);
 const bounds=[0,1].map(i=>[Math.min(...plane.map(p=>p[i])),Math.max(...plane.map(p=>p[i]))]);
 const scale=760/Math.max(...bounds.map(([a,b])=>b-a));
 const screen=plane.map(p=>p.map((v,i)=>(512+scale*(v-(bounds[i][0]+bounds[i][1])/2)).toFixed(2)));
 const polys=mesh.faces.map(({ids,m})=>{
  const [p,q,r]=ids.map(i=>points[i]),u=q.map((v,i)=>v-p[i]),v=r.map((v,i)=>v-p[i]);
  const norm=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
  const light=.55+.64*Math.max(0,(-norm[0]*.36+norm[1]*.7+norm[2]*.61)/Math.hypot(...norm));
  const hex='#'+palette[m].map(c=>Math.min(255,Math.round(c*light)).toString(16).padStart(2,'0')).join('');
  return [ids.reduce((s,i)=>s+points[i][2],0)/ids.length,'<polygon points="'+ids.map(i=>screen[i].join(',')).join(' ')+'" fill="'+hex+'" stroke="'+hex+'" stroke-width="1"/>'];
 }).sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join('');
 return '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024"><title>'+name+'</title><g>'+polys+'</g></svg>\n';
}
function obj(mesh,name){
 return ['o '+name,...mesh.vertices.map(v=>'v '+v.map(x=>x.toFixed(6)).join(' ')),...mesh.faces.map(f=>'f '+f.ids.map(i=>i+1).join(' '))].join('\n')+'\n';
}
for(const [group,name,,params,kind] of catalog){const dir=new URL('./'+group+'/',import.meta.url);await mkdir(dir,{recursive:true});const m=build(params,kind);await writeFile(new URL(name+'-v01.svg',dir),render(m,name),{flag:'wx'});await writeFile(new URL(name+'-v01.obj',dir),obj(m,name),{flag:'wx'});}
