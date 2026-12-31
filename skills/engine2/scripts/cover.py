"""Vertical cover from a clean frame of the film.
The title sits low enough to survive the 3:4 crop of the Instagram profile grid. Add --high for the taller look.
usage: cover.py SECONDS "WHITE LINE," "YELLOW LINE?" ["badge"] [out.jpg] [--high]   (run asm.py 1080 1920 4 first)"""
import base
import sys,base64,io,numpy as np
from pw import page,FILM
from PIL import Image,ImageDraw,ImageFont,ImageFilter
HI='--high' in sys.argv;sys.argv=[x for x in sys.argv if x!='--high'];Y=(215,400) if HI else (375,555)
t,a,b=float(sys.argv[1]),sys.argv[2],sys.argv[3];badge=sys.argv[4] if len(sys.argv)>4 else '';out=sys.argv[5] if len(sys.argv)>5 else 'cover.jpg'
with page(FILM,raf=False) as pg:d=pg.evaluate("t=>{film.render(t);return document.getElementById('c').toDataURL('image/png')}",t)
im=np.asarray(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((1080,1920)))[...,::-1].astype(np.float32);y=np.arange(1920)[:,None,None]
im*=1-.6*np.clip((760-y)/420,0,1)**.8;P=Image.fromarray(np.clip(im*1.1,0,255).astype(np.uint8)[...,::-1]).convert('RGBA');F=lambda s:ImageFont.truetype('Poppins-Bold.ttf',s)
def txt(s,xy,sz,c):
    while F(sz).getlength(s)>1000:sz-=2
    l=Image.new('RGBA',P.size);ImageDraw.Draw(l).text(xy,s,font=F(sz),fill=(0,0,0,235),anchor='mm',stroke_width=10,stroke_fill=(0,0,0,235));P.alpha_composite(l.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(P).text(xy,s,font=F(sz),fill=c,anchor='mm',stroke_width=5,stroke_fill=(8,10,14))
txt(a,(540,Y[0]),150,'#ffffff');txt(b,(540,Y[1]),156,'#FFD714')
if badge:
    w=F(62).getlength(badge)+60;d=ImageDraw.Draw(P);d.rounded_rectangle((1040-w,1110,1040,1226),22,fill='#FFD714');d.text((1040-w/2,1168),badge,font=F(62),fill='#10131a',anchor='mm')
txt('YOUR BRAND',(540,1840),46,'#ffffff');P=P.convert('RGB');P.save(out,quality=94);P.resize((270,480),Image.LANCZOS).save('cover_small.jpg');P.crop((0,240,1080,1680)).resize((405,540),Image.LANCZOS).save('cover_grid.jpg')  # what the profile grid shows
