import cv2,numpy as np,json,math,wave,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import re
VO=eval('dict('+re.search(r'VO=dict\((.*)\)',open('audio.py').read()).group(1)+')')
FPS=30;W,H=1080,1920;PX=443.;CW,CH=1620,2160
cv2.setNumThreads(1)
def pm(im):
    a=cv2.merge([im[:,:,3]]*3); return np.dstack([cv2.multiply(im[:,:,:3],a,scale=1/255),im[:,:,3]])
@lru_cache(None)
def raw(n): return pm(cv2.imread(f'r/{n}.png',-1))
@lru_cache(None)
def sprite(st,m,ey):
    b=raw(st+'_X').copy(); J=json.load(open(f'r/{st}.json'))
    def paste(k,bb):
        p=f'{st}_{k}'
        if k=='X' or not os.path.exists(f'r/{p}.png'): return
        s=raw(p); x0,x1,y0,y1=bb; a,c=int(x0*CW)+3,int(x1*CW)-3; d,e=int((1-y1)*CH)+3,int((1-y0)*CH)-3; b[d:e,a:c]=s[d:e,a:c]
    paste(ey or 'X',J['be']); paste(m,J['bm']); return b
gx,gy=np.meshgrid(np.arange(CW,dtype='f4'),np.arange(CH,dtype='f4'))
def blend(dst,src,mask=None):
    ia=cv2.merge([255-src[:,:,3]]*3); return cv2.add(cv2.multiply(dst,ia,scale=1/255),src[:,:,:3])
def place(dst,sp,cx,cy,sc,yaw=0,pitch=0,lean=0,sq=1,rx=1.0,bri=1):
    """body centre (world 0,-.1) goes to cx,cy ; yaw/pitch px bulge; lean deg ; sq vertical stretch"""
    ox,oy=CW/2,CH/2+.1*PX
    X,Y=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4')) if False else (GX,GY)
    c,s=math.cos(math.radians(lean)),math.sin(math.radians(lean)); py=cy+1.2*PX*sc
    dx=X-cx;dy=Y-py; u=(c*dx+s*dy)/sc*math.sqrt(sq); v=(-s*dx+c*dy)/sc/sq
    u=u+ox; v=v+oy+1.2*PX
    if yaw or pitch:
        d=cv2.sqrt(cv2.max(1-((u-ox)/(rx*PX))**2-((v-oy)/(1.35*PX))**2,0)); u=u-yaw*d; v=v-pitch*d
    q=cv2.remap(sp,u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    if bri!=1: q[:,:,:3]=cv2.convertScaleAbs(q[:,:,:3],alpha=float(bri))
    return blend(dst,q)
GX,GY=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'))
@lru_cache(None)
def small(st,m,ey,k):
    s=sprite(st,m,ey); return cv2.GaussianBlur(s,(0,0),k)
@lru_cache(None)
def bgim(n,blur,tint):
    im=cv2.imread(f'bg/{n}.png')[:,:,:3]
    if blur: q=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),blur/4); im=cv2.resize(q,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
    if tint: im=np.dstack([cv2.convertScaleAbs(im[:,:,i],alpha=tint[i]) for i in range(3)])
    return im
def bg(n,x,y,z,blur=0,tint=None):
    im=bgim(n,blur,tint); h,w=im.shape[:2]; s=z*W/w
    return cv2.warpAffine(im,np.float32([[s,0,W/2-x*w*s],[0,s,H/2-y*h*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# --- lipsync
def lips():
    seq={}
    for k,t0 in VO.items():
        w=wave.open(f'a/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; n=1600; L=[]
        for i in range(0,len(x),n):
            c=x[max(0,i-400):i+n+400]; F=abs(np.fft.rfft(c*np.hanning(len(c)))); q=np.fft.rfftfreq(len(c),1/48000)
            r=np.sqrt((c**2).mean()); lo=F[(q>200)&(q<550)].sum();mi=F[(q>550)&(q<1100)].sum();hi=F[(q>1600)&(q<3000)].sum();L.append((r,lo,mi,hi))
        L=np.array(L); r=L[:,0]/np.percentile(L[:,0],92); out=[]
        for a,(z,lo,mi,hi) in zip(r,L):
            if a<.16: m='X'
            elif a<.42: m='E'
            elif mi>lo*1.05: m='W' if a>.9 else 'A'
            elif hi>lo*.55: m='E' if a<.7 else 'A'
            else: m='O'
            out.append(m)
        for i in range(0,len(out)-1,2): out[i+1]=out[i]   # on twos
        for i,m in enumerate(out): seq[int(t0*FPS)+i]=(k,m,min(1,r[i]))
    return seq
LS=lips(); DUR={k:wave.open(f'a/{k}.wav').getnframes()/48000 for k in VO}
def talk(f,pref):
    q=LS.get(f); return (q[1],q[2]) if q and q[0][0]==pref else ('X',0)
def energy(f,pref): return sum(talk(f+i,pref)[1]*w for i,w in((-3,.1),(-2,.2),(-1,.25),(0,.25),(1,.2)))
def blink(f,ts):
    for t in ts:
        d=f-int(t*FPS)
        if d in(0,4): return 'half'
        if 0<d<4: return 'blink'
# --- text
FB='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
@lru_cache(None)
def font(sz,w=900): f=ImageFont.truetype(FB,sz); f.set_variation_by_axes([w]); return f
def tocv(im): return pm(cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA))
@lru_cache(None)
def cap(words,hi):
    im=Image.new('RGBA',(W,330)); d=ImageDraw.Draw(im); F=font(74); lines=[[]];
    for w in words:
        if lines[-1] and d.textlength(' '.join(lines[-1]+[w]),F)>860: lines.append([])
        lines[-1].append(w)
    i=0; y=165-len(lines)*46
    for l in lines:
        x=(W-d.textlength(' '.join(l),F))/2
        for w in l:
            d.text((x,y+5),w,font=F,fill=(0,0,0,150),stroke_width=13,stroke_fill=(0,0,0,90)); d.text((x,y),w,font=F,fill=(255,214,40) if i==hi else (255,255,255),stroke_width=9,stroke_fill=(28,8,20)); x+=d.textlength(w+' ',F); i+=1
        y+=92
    return tocv(im)
CAP=dict(p1=["Si alguien se opone","a esta boda,","que hable ahora..."],p2=["o que se pudra","para siempre."],g1=["¿Nadie, no?","¡Perfecto!","¡Continúe, continúe!"],t1=["¡DETENED LA BODA!"],t2=["¡Este plátano","es un impostor!"],t3=["El verdadero Plácido...","¡SOY YO!"],g2=["¡Rosaura,","te lo puedo explicar!"],l1=["¡IMPOSIBLE!"],l2=["¡Si a ti te hice","BATIDO hace tres años!"],m1=["¡¿SUEGRA?!"],m2=["Entonces..."],m3=["¿de quién es la SEMILLA","que llevo dentro?"])
CT=[]
for k,ch in CAP.items():
    tot=sum(len(c)+2 for c in ch); t=VO[k]
    for c in ch:
        d=DUR[k]*(len(c)+2)/tot; ws=c.split(); L=sum(len(w)+1 for w in ws); u=t; tt=[]
        for w in ws: tt.append(u); u+=d*(len(w)+1)/L
        CT.append([t,t+d,tuple(ws),tt]); t+=d
for a,b in zip(CT,CT[1:]): a[1]=min(a[1]+.35,b[0])
CT[-1][1]+=.5
for c in CT:
    for cut in (4.35,18.7,26.2,27.1):
        if c[0]<cut<c[1]: c[1]=cut
def over(fr,sp,x,y,sc=1,al=1):
    h,w=sp.shape[:2]; M=np.float32([[sc,0,x-w*sc/2],[0,sc,y-h*sc/2]]); q=cv2.warpAffine(sp,M,(W,H),flags=cv2.INTER_LINEAR)
    if al<1: q=cv2.convertScaleAbs(q,alpha=al)
    return blend(fr,q)
def captions(fr,t):
    for a,b,ws,tt in CT:
        if a<=t<b:
            hi=max([i for i,u in enumerate(tt) if u<=t] or [0]); p=min(1,(t-a)/.13); return over(fr,cap(ws,hi),W/2,1420,.8+.2*p+.06*math.sin(math.pi*p))
    return fr
@lru_cache(None)
def title(kind):
    im=Image.new('RGBA',(W,620)); d=ImageDraw.Draw(im)
    def T(s,y,sz,col,st=12,w=900,tr=0):
        F=font(sz,w); L=d.textlength(s,F); d.text(((W-L)/2,y+8),s,font=F,fill=(0,0,0,120),stroke_width=st+4,stroke_fill=(0,0,0,90)); d.text(((W-L)/2,y),s,font=F,fill=col,stroke_width=st,stroke_fill=(70,5,30))
    if kind=='t': T('AMOR MADURO',66,110,(255,214,60),14); T('Capítulo 1: La boda',235,56,(255,255,255),9,800)
    if kind=='c': T('CONTINUARÁ...',60,108,(255,214,60),14)
    if kind=='v': T('Qui diu la veritat?',60,78,(255,255,255),11)
    return tocv(im)
@lru_cache(None)
def tag(s,col):
    F=font(62); w=int(F.getlength(s))+90; im=Image.new('RGBA',(w+20,150)); d=ImageDraw.Draw(im); d.rounded_rectangle((14,20,w+14,136),58,fill=(0,0,0,110)); d.rounded_rectangle((10,10,w+10,126),58,fill=col,outline=(255,255,255),width=6); d.text((55,28),s,font=F,fill=(255,255,255)); return tocv(im)
@lru_cache(None)
def tear():
    im=Image.new('RGBA',(120,180)); d=ImageDraw.Draw(im); p=[(60,6)]+[(60+44*math.sin(a),118-44*math.cos(a)) for a in np.linspace(.75,2*math.pi-.75,50)]; d.polygon(p,fill=(190,225,255,150),outline=(255,255,255,200),width=4); d.ellipse((34,95,56,125),fill=(255,255,255,240)); d.arc((28,86,92,150),20,110,fill=(255,255,255,170),width=6); return cv2.GaussianBlur(tocv(im),(0,0),1.3)
# --- helpers
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def eout(x): x=min(1,max(0,x)); return 1-(1-x)**4
def shake(f,a): return a*math.sin(f*2.9),a*math.cos(f*3.7)
yy,xx=np.mgrid[0:H,0:W].astype('f4'); vig=1-.42*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H*1.0)*1.25-.25,0,1)**1.5; VIG=np.dstack([(vig*255).astype('u1')]*3)
def finish(fr,sat=1.12,fg=None):
    if fg: fr=front(fr,*fg)
    b=cv2.resize(fr,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.subtract(b,(150,150,150,0)); b=cv2.GaussianBlur(b,(0,0),12); fr=cv2.addWeighted(fr,1,cv2.resize(b,(W,H)),.9,0)
    g=cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); fr=cv2.addWeighted(fr,sat,g,1-sat,0); return cv2.multiply(fr,VIG,scale=1/255)
@lru_cache(None)
def rays():
    r=np.zeros((H,W),'f4'); an=np.arctan2(yy-820,xx-540); R=np.hypot(yy-820,xx-540)
    r=(.5+.5*np.sin(an*17+1))*(.5+.5*np.sin(an*29))+.25; r*=np.exp(-R/620); r=cv2.GaussianBlur(r,(0,0),6)
    return np.clip(r[:,:,None]*np.array([90,170,235])*1.0,0,255).astype('u1')
def cu(f,t,st,m,ey,bgx,z=1.05,e=0,yaw=0,pitch=0,lean=0,sq=1,cx=540,cy=1010,rx=1.0,tint=None,blur=16,bz=1.7,bn='altar',sh=(0,0)):
    fr=bg(bn,bgx-yaw*.0002,.42,bz*(1+(z-1.05)*.45),blur,tint)
    br=1+.006*math.sin(t*2.6)
    return place(fr,sprite(st,m,ey),cx+sh[0]*.5,cy-e*14+sh[1]*.5,z,yaw,pitch-e*10,lean,sq*br*(1+.022*e),rx)
@lru_cache(None)
def fgb(tint):
    im=raw_fg(); im=cv2.GaussianBlur(cv2.copyMakeBorder(im,60,60,0,0,cv2.BORDER_CONSTANT),(0,0),9); 
    return np.dstack([cv2.convertScaleAbs(im[:,:,i],alpha=(tint or (1,1,1))[i]*.92) for i in range(3)]+[im[:,:,3]])
def front(fr,t,z,x=0,tint=None):
    q=fgb(tint); s=1.75*z; y=H-430*z
    return blend(fr,cv2.warpAffine(q,np.float32([[s,0,W/2-s*q.shape[1]/2+x+6*math.sin(t*.9)],[0,s,y-s*190]]),(W,H)))
OFF={'groom':.02,'twin':.02}
def shot(f):
    t=f/FPS
    if t<2.9:
        k=ease(t/2.9); z=1+.07*k; fr=bg('altar',.5,.5-.005*k,z)
        m,e=talk(f,'p'); en=energy(f,'p')
        def w(st,mo,ey,x,y,s,**a):
            nonlocal fr; fr=place(fr,small(st,mo,ey,.7),540+(x-540)*z,960+(y-960)*z,s*z,**a)
        w('pine_talk',m,blink(f,(1.3,)),540,815,.62,lean=1.2*math.sin(t*1.7),pitch=-10*en,sq=1+.02*en)
        w('straw_happy','X',blink(f,(.9,2.3)),250,1180,.60,lean=2.2*math.sin(t*2.1),yaw=26,sq=1+.012*math.sin(t*4))
        gz='gR' if 1.0<t<1.5 else 'gL' if 1.5<=t<2.1 else blink(f,(2.4,)); fr=fr
        w('groom','X',gz,830,1180,.62,lean=-1.5+.8*math.sin(t*9),yaw=-26)
        # moustache for the wide shot
        fr=place(fr,small('groom_mous','X',None,.7) if False else cv2.GaussianBlur(raw('groom_mous'),(0,0),.7),540+(830-540)*z,960+(1180-960)*z,.62*z,yaw=-26,lean=-1.5+.8*math.sin(t*9))
        fg=raw_fg(); s=1.02*z*W/fg.shape[1]; q=cv2.warpAffine(fg,np.float32([[s,0,W/2-s*fg.shape[1]/2],[0,s,960+(1300-960)*z]]),(W,H)); fr=blend(fr,q)
        if q[-1].max()<10 or 1: pass
        fr=finish(fr)
        if t<2.75: p=eout(t/.35); fr=over(fr,title('t'),W/2,430,.7+.3*p,1 if t<2.5 else (2.75-t)/.25)
        return fr
    if t<4.35:
        u=(t-2.9)/1.45; return finish(cu(f,t,'lemon','X','gL' if t>3.35 else blink(f,(3.2,)),.3,z=1.02+.07*ease(u),yaw=-34*ease((t-3.3)/.25),lean=-1.5-2*ease((t-3.3)/.3)),fg=(t,1.0,90))
    if t<6.1:
        m,e=talk(f,'p'); en=energy(f,'p'); u=(t-4.35)/1.75; return finish(cu(f,t,'pine_talk',m,'gL' if 5.3<t<5.7 else blink(f,(5.85,)),.5,z=1.05+.12*ease(u),e=en,yaw=14*math.sin(t*2.2),lean=1.5*math.sin(t*2),cy=1030),fg=(t,1.0,-60))
    if t<10.1:
        m,e=talk(f,'g'); en=energy(f,'g'); u=t-6.1; gz=None
        for a,b,g in((6.1,6.5,'gL'),(6.8,7.2,'gR'),(8.2,8.5,'gL'),(9.3,9.8,'gR')):
            if a<=t<b: gz=g
        gz=gz or blink(f,(6.62,7.4,8.8)); yw={'gL':-30,'gR':30}.get(gz,0); shot.y=shot.y*.7+yw*.3
        L=1.6*math.sin(t*13)*.4+shot.y*.05
        fr=cu(f,t,'groom',m,gz,.72,z=1.10+.03*u/4,e=en,yaw=shot.y,lean=L,cy=1030,cx=520); ms_=raw('groom_mous')
        fr=place(fr,ms_,520,1030-en*14-(5 if m in 'AW' else 2 if m in'EO' else 0),1.10+.03*u/4,shot.y,-en*10,L,(1+.006*math.sin(t*2.6))*(1+.022*en))
        # sweat
        for i,(x,s0) in enumerate(((752,6.6),(262,7.9),(752,8.9))):
            d=t-s0
            if 0<d<1.1: fr=over(fr,tear(),x+shot.y*.4,900+230*d*d,.36*min(1,d*6),min(1,(1.1-d)*5))
        return finish(fr,fg=(t,1.05,40))
    if t<12.3:
        u=t-10.1; a=max(0,1-u*1.6); sh=shake(f,34*a*a); z=1+.16*ease(u/2.2)+.1*a
        fr=bg('door',.5+sh[0]/3000,.5+sh[1]/3000,z); fr=cv2.addWeighted(fr,1,rays(),.55+.35*a,0)
        m,e=talk(f,'t'); en=energy(f,'t'); s=(.40+.12*ease(u/2.2))*1.15
        lit=.35+.65*ease((u-.5)/.6)
        fr=place(fr,small('twin',m,None,.8),540+sh[0],1065+sh[1]+60*(z-1),s,lean=1.2*math.sin(t*2),pitch=-12*en,sq=1+.03*en,bri=lit)
        fr=finish(fr); fl=max(0,1-u*4.5);
        return cv2.addWeighted(fr,1-fl,np.full_like(fr,255),fl,0) if fl else fr
    if t<14.4:
        i=int((t-12.3)/.7+1e-6); i=min(i,2); u=t-12.3-.7*i; st,x,cy=(('straw_shock',.3,1000),('lemon_shock',.38,1010),('pine_shock',.5,1060))[i]
        z=.86+.34*eout(u/.28)+.03*u; sh=shake(f,10*max(0,1-u*2.5)); mm='X' if st!='lemon_shock' else 'W'
        return finish(cu(f,t,st,mm,None,x,z=z,sq=1+.07*math.exp(-u*9)*math.cos(u*30),sh=sh,cy=cy,tint=(.75,.68,1.0)),1.18,fg=(t,.8+.25*eout(u/.28),(-90,80,0)[i],(.8,.75,1.)))
    if t<18.7:
        m,e=talk(f,'t'); en=energy(f,'t'); u=(t-14.4)/4.3; b=t>16.35; z=(1.0 if not b else 1.2)+.05*u
        return finish(cu(f,t,'twin',m,blink(f,(15.4,16.3,17.75)),.5,z=z,e=en,yaw=(-22 if not b else 12)+8*math.sin(t*1.8),lean=(-2 if not b else 1.5)+1.2*math.sin(t*2.1),cx=560,cy=1130 if not b else 1170,bn='door',bz=1.35,blur=20,tint=(.72,.72,.85)))
    if t<22.0:
        m,e=talk(f,'g'); en=energy(f,'g'); u=t-18.7; fall=t-20.5
        gz='gL' if 19.6<t<20.0 else ('gR' if 21.55<t<21.8 else blink(f,(18.9,20.15,21.3))); shot.y=shot.y*.7+.3*{'gL':-28,'gR':24}.get(gz,0); L=.8*math.sin(t*11)+shot.y*.05; z=1.12+.13*ease((t-21.1)/.25)
        cy=1030; fr=cu(f,t,'groom',m,gz,.72,z=z,e=en,yaw=shot.y,lean=L,cy=cy,cx=520)
        if fall<1.0:
            mo=raw('groom_mous'); d=max(0,fall)
            if d==0: fr=place(fr,mo,520,cy-en*14,z,shot.y,-en*10,L,(1+.006*math.sin(t*2.6))*(1+.022*en))
            else:
                # detach: peel, then fall with rotation about its own centre
                mx,my=CW/2+.02*PX,CH/2+.03*PX; an=-28*min(1,d*5)+(-60*math.sin(d*5) if d>.2 else 0); X=520+(.02*PX)*z+70*math.sin(max(0,d-.2)*7); Y=cy-.07*PX*z+ (max(0,d-.2)**1.6)*1350
                M=cv2.getRotationMatrix2D((mx,my),an,z); M[:,2]+=(X-mx,Y-my); fr=blend(fr,cv2.warpAffine(mo,M,(W,H)))
        return finish(fr,fg=(t,z*.94,40))
    if t<26.2:
        m,e=talk(f,'l'); en=energy(f,'l'); a=t-22.0; b=t>23.35; z=1.16-.08*eout(a/.3) if not b else 1.02+.12*ease((t-23.35)/2.8); sh=shake(f,8*max(0,1-a*2.5))
        return finish(cu(f,t,'lemon_shock',m,blink(f,(23.3,25.1)),.3,z=z,e=en,yaw=18*math.sin(t*2.3),lean=2.2*math.sin(t*2.7),sh=sh,cy=1010),fg=(t,z*.95,80))
    if t<27.1:
        m,e=talk(f,'m'); u=t-26.2; en=energy(f,'m'); mo='A' if m in'AWE' else 'O' if m=='O' else 'X'
        return finish(cu(f,t,'straw_shock',mo,None,.3,z=.95+.24*eout(u/.25),e=en,yaw=26,lean=2,sh=shake(f,9*max(0,1-u*2.5))),1.15,fg=(t,1.05,-80))
    if t<31.6:
        m,e=talk(f,'m'); en=energy(f,'m'); u=(t-27.1)/4.5; z=1.0+.24*ease(u); ey='gL' if 27.3<t<28.35 or 30.0<t<30.5 else blink(f,(28.4,29.4,31.0)); ya=10*math.sin(t*1.5); le=2.5*math.sin(t*1.3); cy=1000+40*u
        fr=cu(f,t,'straw_sad',m,ey,.3,z=z,e=en,yaw=ya,lean=le,cy=cy,tint=(.95,.62,.62),blur=22)
        for sx,s0 in((-1,28.45),(1,29.45),(-1,30.5)):
            d=t-s0
            if 0<d<1.7:
                q=ease(min(1,d/1.7)); X=540+(sx*.36*PX+sx*.05*PX*math.sin(q*3))*z+ya*z; Y=cy+(-.10+ .02+ .62*q)*PX*z+ -.0*PX; fr=over(fr,tear(),X,Y,.52*min(1,d*5)*z,min(1,(1.7-d)*4))
        return finish(fr,fg=(t,z,-80,(.95,.68,.68)))
    u=t-31.6; z=1+.02*u
    a=cu(f,t,'groom','X',blink(f,(32.6,34.4)) or 'gR',.72,z=.86*z,cy=690,cx=520,yaw=14,lean=-2+.6*math.sin(t*10)); a=place(a,raw('groom_mous'),520,690,.86*z,14,0,-2+.6*math.sin(t*10),1+.006*math.sin(t*2.6))
    b=cu(f,t,'twin','X',blink(f,(33.4,35.0)),.5,z=.80*z,cy=1580,cx=560,bn='door',bz=1.35,blur=20,tint=(.6,.6,.9),lean=1.5*math.sin(t*1.7))
    s=eout(u/.3); y0=960; cut=lambda x:y0+(x-540)*.12
    M=np.zeros((H,W),'u1'); cv2.fillPoly(M,[np.array([[0,int(cut(0))],[W,int(cut(W))],[W,H],[0,H]])],255)
    fr=a.copy(); dx=int((1-s)*W); a2=np.roll(a,-0,1); fr=cv2.copyTo(b,M,a2.copy()); fr=finish(fr); cv2.line(fr,(0,int(cut(0))),(W,int(cut(W))),(255,255,255),14,cv2.LINE_AA)
    fr=over(fr,tag('EQUIPO BIGOTE',(214,120,10)),325,215,min(1,.01+eout((u-.75)/.25))); fr=over(fr,tag('EQUIPO PARCHE',(150,10,45)),740,1700,min(1,.01+eout((u-.75)/.25)))
    if u>1.5: fr=over(fr,title('c'),W/2,1160,.7+.3*eout((u-1.5)/.25))
    fl=max(0,1-u*6); fr=cv2.addWeighted(fr,1-fl,np.full_like(fr,255),fl,0) if fl else fr
    return fr
shot.y=0
@lru_cache(None)
def raw_fg(): return pm(cv2.imread('bg/fg.png',-1))
def frame(f):
    fr=shot(f); return captions(fr,f/FPS)
if __name__=='__main__':
    if sys.argv[1]=='s':
        T=[float(x) for x in sys.argv[2:]]; ims=[]
        for t in T: ims.append(cv2.resize(frame(int(round(t*FPS))),(540,960),interpolation=cv2.INTER_AREA))
        n=5; ims+= [np.zeros_like(ims[0])]*((-len(ims))%n); cv2.imwrite('st.jpg',np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]),[1,90])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp.mp4',o)
