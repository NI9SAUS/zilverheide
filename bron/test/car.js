// heel seizoen: holes niet laden maar scores invullen en telkens afrekenen; daarna controle
const {open}=require('./lib.js');(async()=>{const {b,p}=await open(200,390);
console.log(await p.evaluate(()=>{const z=__zg,o=[];z.act.newcar();let m=z.S.car.money;for(let e=0;e<11;e++){z.act.event();const r=z.rd();r.s=r.h.map((h,i)=>z.HOLES[h].p+[0,-1,0,1,0,0,-1,0,0][i%9]);const n=z.fin();const c=z.S.car;o.push([e,r.h.length,c.money-m,c.ev,c.season,c.my,(n.match(/<h2[^>]*>.*?<\/h2>/)||[''])[0].slice(4,-5),n.includes('missed')?'-':'doel',c.money>1e7?'!':'' ].join(' '));m=c.money}
const tot=[];for(const l of['Makkelijk','Normaal','Pro']){z.S.lvl=l;tot.push(l+' '+z.sims())}return o.join('\n')+'\n'+tot.join('\n')}));process.exit()})()
