// stap.js hole weer naam q club|- : zwaai en vlucht op vaste 60 fps
const {open,play}=require('./lib.js');(async()=>{const[h,w,n,q]=process.argv.slice(2);process.env.Q=q;const{b,p}=await open(393,852);await play(p,h);await p.evaluate(w=>__zg.wx(w),w);await p.waitForTimeout(1200);
await p.evaluate(()=>{let T=performance.now(),Q=[];performance.now=()=>T;window.requestAnimationFrame=f=>{Q.push(f);return Q.length};window.step=k=>{for(let i=0;i<k;i++){T+=16.7;const q=Q;Q=[];q.forEach(f=>f(T))}return __zg.st()+' '+Q.length}});await p.waitForTimeout(600);
console.log(n,await p.evaluate(()=>step(3)));
const snap=async k=>{const u=await p.evaluate(()=>{const s=step(1);return[s,document.querySelector('#c').toDataURL('image/png')]});require('fs').writeFileSync(`n_${n}_${k}.png`,Buffer.from(u[1].split(',')[1],'base64'));return u[0]};
await p.evaluate(()=>{__zg.set({th:-2.1,c:-1.5});__zg.setSt({});__zg.strike(__zg.dbg().tickP||1,0,150)});
let o=[];o.push(await p.evaluate(()=>step(9)),await snap(0));o.push(await p.evaluate(()=>step(3)),await snap(1));o.push(await p.evaluate(()=>step(6)),await snap(2));o.push(await p.evaluate(()=>step(45)),await snap(3));console.log(o.join(' | '));process.exit()})()
