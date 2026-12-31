const {open}=require('./lib.js');(async()=>{const{b,p}=await open(393,852);await p.waitForTimeout(500);console.log('start goed');process.exit()})()
