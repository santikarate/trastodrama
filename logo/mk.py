from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import os,numpy as np
tv=Image.open('tv.png').convert('RGBA'); a_=tv.split()[3]; tv=ImageEnhance.Color(tv.convert('RGB')).enhance(1.3).convert('RGBA'); tv.putalpha(a_); tv=tv.crop(tv.getbbox()); cu=Image.open('curtain.png').convert('RGB'); F='LilitaOne-Regular.ttf'
def fit(im,w=None,h=None): k=w/im.width if w else h/im.height; return im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
def spot(W,H,cx,cy,r,lo=.42):
    s=Image.new('L',(W//4,H//4)); a=np.hypot((np.arange(W//4)[None]-cx/4)/(r/4),(np.arange(H//4)[:,None]-cy/4)/(r/4)); g=lo+(1.25-lo)*np.exp(-(a**2)*.9); return np.asarray(Image.fromarray(np.clip(g*200,0,255).astype('u1')).resize((W,H),Image.BICUBIC)).astype('f4')/200
def back(W,H,cx,cy,r,z=1):
    k=max(W/cu.width,H/cu.height)*z; b=cu.resize((round(cu.width*k),round(cu.height*k)),Image.LANCZOS); x=(b.width-W)//2;y=(b.height-H)//2; b=b.crop((x,y,x+W,y+H)); return Image.fromarray(np.clip(np.asarray(b)*spot(W,H,cx,cy,r)[...,None],0,255).astype('u1')).convert('RGBA')
def put(bg,im,x,y,sh=.55,off=22,bl=26):
    s=Image.new('RGBA',bg.size); m=im.split()[3].point(lambda v:int(v*sh)); s.paste((25,0,12,255),(x+off,y+off),m); s=s.filter(ImageFilter.GaussianBlur(bl)); bg.alpha_composite(s); bg.alpha_composite(im,(x,y)); return bg
def word(sz,lines=('TRASTO','DRAMA')):
    f=ImageFont.truetype(F,sz); st=round(sz*.075); W=max(int(f.getlength(l)) for l in lines)+st*4; lh=round(sz*.90); im=Image.new('RGBA',(W,lh*len(lines)+st*5+round(sz*.12))); d=ImageDraw.Draw(im)
    for dy,c in((round(sz*.06),(58,3,28,255)),(0,None)):
        for i,l in enumerate(lines):
            x=(W-f.getlength(l))/2; y=st*1.6+i*lh+dy; d.text((x,y),l,font=f,fill=(255,205,46) if i==0 else (255,247,232),stroke_width=st,stroke_fill=(58,3,28))
    if 1:
        for i,l in enumerate(lines): d.text(((W-f.getlength(l))/2,st*1.6+i*lh),l,font=f,fill=(255,205,46) if i==0 else (255,247,232))
    return im.crop(im.getbbox())
# avatar
A=back(1080,1080,540,520,520,1.15); t=fit(tv,w=755); y=(1080-t.height)//2-22; put(A,t,(1080-t.width)//2,y); A.convert('RGB').save('Trastodrama_avatar.png')
# logo complet transparent i sobre fons
w=word(330); t=fit(tv,w=820); G=Image.new('RGBA',(max(w.width,t.width)+80,t.height+w.height+20)); G.alpha_composite(t,((G.width-t.width)//2,20)); G.alpha_composite(w,((G.width-w.width)//2,t.height-30)); G=G.crop(G.getbbox()); G.save('Trastodrama_logo_transparente.png')
# banner YouTube, zona segura 1546x423
B=back(2560,1440,1280,720,900); t=fit(tv,h=405); w=word(150); f=ImageFont.truetype(F,46); tag='Microseries de cosas con demasiados sentimientos'
g=50; tot=t.width+g+max(w.width,980); x=(2560-tot)//2; put(B,t,x,720-t.height//2-4,off=12,bl=16); tx=x+t.width+g; yy=720-(w.height+70)//2; put(B,w,tx,yy,.4,8,10); d=ImageDraw.Draw(B); d.text((tx+8,yy+w.height+14),tag,font=f,fill=(255,247,232),stroke_width=5,stroke_fill=(58,3,28)); print('text fins a',tx+8+f.getlength(tag),'<=',1280+773,'x0',x,'>=',507)
B.convert('RGB').save('Trastodrama_banner_YouTube.jpg',quality=93)
# preview
P=Image.new('RGB',(1700,1180),(240,240,240)); m=Image.new('L',(1080,1080)); ImageDraw.Draw(m).ellipse((0,0,1079,1079),fill=255); c=Image.new('RGB',(1080,1080),(255,255,255)); c.paste(A.convert('RGB'),mask=m)
P.paste(c.resize((520,520),Image.LANCZOS),(20,20)); P.paste(c.resize((96,96),Image.LANCZOS),(560,40)); P.paste(c.resize((44,44),Image.LANCZOS),(590,170)); q=fit(G,h=520); P.paste(q,(720,20),q); P.paste(B.convert('RGB').resize((1066,600)),(20,560)); P.save('p.jpg')
