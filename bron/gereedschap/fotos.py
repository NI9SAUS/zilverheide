import json,base64,io
from PIL import Image
D='/tmp/claude-0/s/934987889454/scratchpad/';L=[]
for n in['0-1','1-4','2-5','3-7','4-7','5-3','6-1','7-1','8-4','9-1']:
    m=Image.open(f'{D}t/p_x{n}.png').convert('RGB').crop((40,40,1240,740)).resize((800,467),Image.LANCZOS);b=io.BytesIO();m.save(b,'WEBP',quality=74,method=6);L.append('data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
json.dump(L,open(D+'p4/img.json','w'));print([len(x)//1024 for x in L])
