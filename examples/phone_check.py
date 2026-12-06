# ---------------------------------------------------------------
# Example from The Doll Files operation.
# Specified by the founder; written by a Grok Bot agent.
# Copied from the working file on Dec 5, 2026. Code below this
# header is unchanged except lines marked [REDACTED].
# ---------------------------------------------------------------
# Source: video package, shared/v2/phone_check.py.
# Pulls caption frames at 390 px wide (phone size), OCRs them, and scores
# how well the caption text survives. Writes phone_check.json and a contact sheet.

import json, subprocess, numpy as np, difflib
from PIL import Image, ImageDraw, ImageFont
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR()
cues=sorted(json.load(open('v2_timeline.json'))['cues'])
orig=json.load(open('[REDACTED]/cards_fixed.json'))  # [REDACTED] working-folder path
flag=[(a,t) for a,b,t in orig if len(t)/((b-a)/24)>20]
print(len(flag),'flagged originals')
V='thiel-SILENT-PROPOSED-v2-3m38.mp4'
res=[];tiles=[]
for a,t in flag:
    c=[q for q in cues if q[2]==t][0]
    mid=(c[0]+c[1])/2/24
    f=f'/tmp/ph_{c[0]}.png'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(mid),'-i',V,'-frames:v','1','-vf','scale=390:-2:flags=area',f])
    im=Image.open(f).convert('RGB'); 
    r,_=ocr(np.array(im)); got=' '.join(x[1] for x in (r or []) )
    # caption area only: band rows
    band=im.crop((0,int(im.height*0.80),390,im.height)); r2,_=ocr(np.array(band.resize((390*2,band.height*2),Image.LANCZOS)))
    got2=' '.join(x[1] for x in (r2 or []))
    sc=difflib.SequenceMatcher(None,t.lower().replace('.',''),got2.lower().replace('.','')).ratio()
    d=(c[1]-c[0])/24
    res.append(dict(start=c[0]/24,text=t,dur=d,cps=len(t)/d,ocr_native=got,ocr_band2x=got2,match=round(sc,2)))
    tiles.append((band,f"{c[0]/24:.1f}s {len(t)/d:.1f}cps"))
json.dump(res,open('phone_check.json','w'),indent=1)
for r in res: print(round(r['start'],2),round(r['cps'],1),r['match'],'|',r['text'],'|',r['ocr_band2x'])
# contact sheet at 390 wide
fh=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
cols=2; rows=(len(tiles)+1)//2; cw=390; ch=band.height+16
sheet=Image.new('RGB',(cols*(cw+8),rows*(ch+4)),(30,30,30)); d=ImageDraw.Draw(sheet)
for k,(b,lab) in enumerate(tiles):
    x=(k%cols)*(cw+8); y=(k//cols)*(ch+4); sheet.paste(b,(x,y+14)); d.text((x+2,y),lab,font=fh,fill=(255,255,255))
sheet.save('phone-size-contact-sheet-390px.png'); print(sheet.size)
