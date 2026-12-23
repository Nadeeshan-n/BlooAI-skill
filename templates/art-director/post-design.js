const postDemos=[
 {id:'demo-release',name:'Post demo · AI announcement',caption:'Fictional demonstration. Atlas Preview introduces a layered compute module.',cards:[
  {id:'release-01',headline:'Meet Atlas Preview',subhead:'A layered compute module',body:'A fictional AI hardware announcement.',art:'compute-stack',layout:'top',label:'BLOO / RELEASE NOTES',number:'01',meta:'FICTIONAL DEMONSTRATION',texture:'none'}]},
 {id:'demo-agents',name:'Post demo · AI agents explained',caption:'Illustrative lesson. An agent plans, acts through a tool and uses the result to adjust its next step.',cards:[
  {id:'agents-01',headline:'How agents plan',subhead:'Choose a path toward the goal',body:'The branches represent different possible actions.',art:'branching-plan',layout:'top',label:'BLOO / AI AGENTS',number:'01',meta:'CONCEPTUAL ILLUSTRATION',texture:'dots'},
  {id:'agents-02',headline:'How agents act',subhead:'Send a request to a tool',body:'The tool returns information about the action.',art:'tool-coupler',layout:'bottom',label:'BLOO / AI AGENTS',number:'02',meta:'CONCEPTUAL ILLUSTRATION',texture:'none'},
  {id:'agents-03',headline:'How agents adapt',subhead:'Use the observation',body:'The result can inform the next plan.',art:'loop',layout:'bottom',label:'BLOO / AI AGENTS',number:'03',meta:'CONCEPTUAL ILLUSTRATION',texture:'lines'}]},
 {id:'demo-comparison',name:'Post demo · Hypothetical comparison',caption:'Fictional classroom example. Two systems were assigned illustrative scores for two separate tasks. This is invented data, with no overall ranking.',cards:[
  {id:'compare-01',headline:'Model comparison',subhead:'Task A · Scores out of 100',body:'Common zero baseline. Illustrative values only.',chart:[78,66],artOn:false,layout:'top',label:'BLOO / COMPARISON',number:'01',meta:'HYPOTHETICAL DATA',texture:'none'},
  {id:'compare-02',headline:'Model comparison',subhead:'Task B · Scores out of 100',body:'The ordering changes on this fictional task.',chart:[54,82],artOn:false,layout:'top',label:'BLOO / COMPARISON',number:'02',meta:'HYPOTHETICAL DATA',texture:'none'}]}
];
function validChart(chart){
 return Array.isArray(chart)&&chart.length===2&&chart.every(n=>Number.isInteger(n)&&n>=0&&n<=100)?chart.slice():null;
}
function postChart(o,escapeText){
 const data=validChart(o.chart);if(!data)return '';
 const x=o.w*.23,y=o.h*.64,span=o.w*.56,gap=o.h*.10,barHeight=o.h*.034;
 return '<g aria-label="'+escapeText('Hypothetical scores '+data.join(' and ')+' out of 100')+'">'+data.map((n,i)=>{
  const row=y+i*gap;
  return '<text x="'+(x-14)+'" y="'+(row+barHeight*.82)+'" text-anchor="end" fill="#202428" font-size="'+(o.w*.024)+'">'+(i?'Pine':'Atlas')+'</text><rect x="'+x+'" y="'+row+'" width="'+span+'" height="'+barHeight+'" fill="#C4CBE1"/><rect x="'+x+'" y="'+row+'" width="'+(span*n/100)+'" height="'+barHeight+'" fill="#526FCA"/><text x="'+(x+span+14)+'" y="'+(row+barHeight*.82)+'" fill="#202428" font-size="'+(o.w*.024)+'">'+n+'</text>';
 }).join('')+'<path d="M'+x+' '+(y-12)+'v'+(gap+barHeight+24)+'" stroke="#202428"/></g>';
}
function validatePostCard(o){
 if(!Number.isInteger(o.w)||!Number.isInteger(o.h)||o.w<320||o.h<320||o.w>2700||o.h>2700)throw Error('Invalid image dimensions');
 if(o.chart!=null&&!validChart(o.chart))throw Error('Invalid chart values');
 if(!/^[a-z0-9-]+$/i.test(o.id))throw Error('Invalid image ID');
}
