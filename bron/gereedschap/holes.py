import json,base64,io,numpy as np
from PIL import Image
D='/tmp/claude-0/s/934987889454/scratchpad/t/';o=[];n=0
for c in range(10):
    a=[]
    for i in range(18):
        im=Image.open(f'{D}n_sA{c}_{i}.png').convert('RGB').resize((270,396),Image.LANCZOS);q=np.asarray(im).astype(float)/255;l=q@[.3,.59,.11];g=min(1,max(.62,np.log(.40)/np.log(max(l.mean(),.05))));q=q**g;l=(q@[.3,.59,.11])[...,None];k=np.clip((q[...,2:]-np.maximum(q[...,:1],q[...,1:2]))*3,0,1);q=q*(1-k*.45)+(l*[.75,1.02,1.2]+.03)*k*.45;im=Image.fromarray((np.clip(q,0,1)*255).astype('uint8'));b=io.BytesIO();im.save(b,'WEBP',quality=52,method=6);n+=len(b.getvalue());a.append(base64.b64encode(b.getvalue()).decode())
    o.append(a)
json.dump(o,open('/tmp/claude-0/s/934987889454/scratchpad/p4/holes.json','w'),separators=(',',':'));print(n)
