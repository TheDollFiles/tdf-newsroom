# ---------------------------------------------------------------
# Example from The Doll Files operation.
# Specified by the founder; written by a Grok Bot agent.
# Copied from the working file on Dec 5, 2026. Code below this
# header is unchanged except lines marked [REDACTED].
# ---------------------------------------------------------------
# Source: video-packages/2026-12-02/assets/make_thumbs.py.
# Builds video thumbnails: crop, left-side darkening, auto-fit headline, masthead.

import sys; sys.path.insert(0,'[REDACTED]/brand')  # [REDACTED] working-folder path
from place_doll import place_doll
from PIL import Image, ImageDraw, ImageFont
import numpy as np
BASE='[REDACTED]/video-packages/'  # [REDACTED] working-folder path
PF='[REDACTED]/fonts/PlayfairDisplay%5Bwght%5D.ttf'  # [REDACTED] working-folder path
IV=(250,244,236); RO=(238,150,170); GO=(214,170,96)
def font(s,w='ExtraBold'):
    F=ImageFont.truetype(PF,s); F.set_variation_by_name(w); return F
def cover(im,W,H):
    r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    l=(im.width-W)//2; t=(im.height-H)//2; return im.crop((l,t,l+W,t+H))
def darken_left(im,end,strength=.7):
    W,H=im.size; xs=np.arange(W); ramp=np.clip((end-xs)/(end*0.6),0,1)*strength
    a=np.array(im).astype(np.float32); a=a*(1-ramp[None,:,None])+np.array([8,4,6])*ramp[None,:,None]
    return Image.fromarray(a.astype(np.uint8))
def text_block(im,lines,x,y,size,maxw,gap=1.05,small=None,small_y=None):
    d=ImageDraw.Draw(im)
    for _ in range(60):
        F=font(size); w=max(d.textlength(t,font=F) for t,_ in lines)
        if w<=maxw: break
        size-=4
    lh=int(size*gap)
    for i,(t,c) in enumerate(lines):
        # shadow
        d.text((x+3,y+i*lh+3),t,font=F,fill=(0,0,0))
        d.text((x,y+i*lh),t,font=F,fill=c)
    return y+len(lines)*lh
def masthead(im,x,y,txt='THE DOLL FILES',size=26):
    d=ImageDraw.Draw(im); F=font(size,'SemiBold')
    t=' '.join(txt); d.text((x,y),t,font=F,fill=RO)
def series_tag(im,x,y,size=24):
    d=ImageDraw.Draw(im); F=font(size,'SemiBold'); d.text((x,y),'P O W E R   I S   T H E   P O I N T',font=F,fill=GO)

def thumb16(bg,out,lines,doll_x,doll_h,dark_end=760,doll_y=0,size=118,crop=None):
    im=Image.open(bg).convert('RGB')
    if crop: im=im.crop(crop)
    im=cover(im,1280,720); im=darken_left(im,dark_end)
    im=place_doll(im,doll_x,doll_y,doll_h)
    masthead(im,60,48); y=text_block(im,lines,60,100,size,700)
    series_tag(im,62,y+14,22)
    im.save(out); print(out)

thumb16(BASE+'assets/backgrounds/milei-desk-bg-generated.jpg',BASE+'01-dear-milei/thumbnail.png',
        [('ABOLISH',IV),('CIVIL',RO),('MARRIAGE.',IV)],doll_x=760,doll_h=760,dark_end=800,doll_y=-10,size=150)
thumb16(BASE+'assets/backgrounds/turbines-bg-existing.png',BASE+'02-turbines/thumbnail.png',
        [('THE MEN WITH',IV),('THE TURBINES',RO),('OWN THE AI.',IV)],doll_x=720,doll_h=780,dark_end=860,doll_y=-30,size=120,crop=(300,0,1983,793))
thumb16(BASE+'assets/backgrounds/caputo-corridor-bg-existing.jpg',BASE+'03-caputo-man-who-signs-nothing/thumbnail.png',
        [('THE MAN WHO',IV),('SIGNS',RO),('NOTHING.',IV)],doll_x=760,doll_h=760,dark_end=760,doll_y=-10,size=150)

# 9:16 Thiel short cover 1080x1920
im=Image.open(BASE+'assets/backgrounds/chess-bg-generated-9x16.jpg').convert('RGB'); im=cover(im,1080,1920)
im=place_doll(im,140,640,1000)  # doll lower-middle
d=ImageDraw.Draw(im)
masthead(im,70,90,size=34)
text_block(im,[('A GODFATHER',IV),('IS NOT',RO),('A FATHER.',IV)],70,170,150,940)
series_tag(im,72,560,28)
im.save(BASE+'04-thiel-short/cover-9x16.png'); print('thiel')
