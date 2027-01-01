"""Motor Trastodrama: python3 trasto.py episodios/xx.json salida.mp4   (o  --fotos t1 t2 ... para revisar imágenes)
El episodio es solo un guion JSON; personajes en assets/, decorados en fondos/. Ver GUIA.md."""
import cv2,numpy as np,json,math,wave,subprocess,sys,os,hashlib
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import sonido as S
FPS=30;W,H=1080,1920;PX=443.;CW,CH=1620,2160; cv2.setNumThreads(1); rad=math.radians
PJ=json.load(open(D+'/personajes.json'))
def pm(im): a=cv2.merge([im[:,:,3]]*3); return np.dstack([cv2.multiply(im[:,:,:3],a,scale=1/255),im[:,:,3]])
def viva(im,k):
    if k==1: return im
    g=cv2.cvtColor(cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); return np.dstack([cv2.addWeighted(im[:,:,:3],k,g,1-k,0),im[:,:,3]])
@lru_cache(None)
def raw(n):
    im=cv2.imread(f'{D}/assets/{n}.webp',-1)
    if im is None: raise SystemExit('falta el dibujo '+n)
    return pm(viva(im,1.12))
@lru_cache(90)
def cabeza(p,m,ey):
    b=raw(p+'_X').copy(); J=json.load(open(f'{D}/assets/{p}.json'))
    def pega(k,bb):
        n=f'{p}_{k}'
        if k=='X' or not os.path.exists(f'{D}/assets/{n}.webp'): return
        x0,x1,y0,y1=bb; a,c,d,e=int(x0*CW)+3,int(x1*CW)-3,int((1-y1)*CH)+3,int((1-y0)*CH)-3; b[d:e,a:c]=raw(n)[d:e,a:c]
    pega(ey or 'X',J['be']); pega(m,J['bm']); return b
def blend(dst,src): return cv2.add(cv2.multiply(dst,cv2.merge([255-src[:,:,3]]*3),scale=1/255),src[:,:,:3])
GX,GY=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'))
def capa(dst,sp,A):
    """A: matriz 2x3 sprite->pantalla; solo toca la zona ocupada"""
    h,w=sp.shape[:2]; c=(A[:,:2]@np.array([[0,w,w,0],[0,0,h,h]],float)+A[:,2:]); x0,y0=np.maximum(np.floor(c.min(1)),0).astype(int); x1,y1=np.minimum(np.ceil(c.max(1)),[W,H]).astype(int)
    if x1<=x0 or y1<=y0: return dst
    M=A.copy(); M[:,2]-=[x0,y0]; q=cv2.warpAffine(sp,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR); dst[y0:y1,x0:x1]=blend(dst[y0:y1,x0:x1],q); return dst
def afin(piv,to,ang,s,flip=False,w=CW):
    a=rad(ang); c,q=math.cos(a)*s,math.sin(a)*s; f=-1 if flip else 1
    return np.float64([[c*f,-q,to[0]-c*f*piv[0]+q*piv[1]],[q*f,c,to[1]-q*f*piv[0]-c*piv[1]]])
@lru_cache(None)
def recorte(n):
    im=viva(raw(n),1.3); im[:,:,:3]=cv2.min(cv2.convertScaleAbs(im[:,:,:3],alpha=.93),cv2.merge([im[:,:,3]]*3)); a=cv2.boundingRect((im[:,:,3]>0).astype('u1')); x,y,w,h=a; return im[y:y+h,x:x+w],(x,y)
def cuerpo(dst,sp,cx,cy,sc,yaw,pitch,lean,sq,bri=1):
    ox,oy=CW/2,CH/2+.1*PX; c,s=math.cos(rad(lean)),math.sin(rad(lean)); py=cy+1.2*PX*sc
    r=2.7*PX*sc; x0,x1=max(0,int(cx-r)),min(W,int(cx+r)); y0,y1=max(0,int(cy-r)),min(H,int(cy+r*1.1))
    if x1<=x0 or y1<=y0: return dst
    dx=GX[y0:y1,x0:x1]-cx; dy=GY[y0:y1,x0:x1]-py; u=(c*dx+s*dy)/sc*math.sqrt(sq)+ox; v=(-s*dx+c*dy)/sc/sq+oy+1.2*PX
    d=cv2.sqrt(cv2.max(1-((u-ox)/PX)**2-((v-oy)/(1.35*PX))**2,0)); u=u-yaw*d; v=v-pitch*d
    q=cv2.remap(sp,u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR)
    if bri!=1: q[:,:,:3]=cv2.convertScaleAbs(q[:,:,:3],alpha=float(bri))
    dst[y0:y1,x0:x1]=blend(dst[y0:y1,x0:x1],q); return dst
# poses: (brazo izq, antebrazo izq, brazo der, antebrazo der). 0 = abajo, 90 = hacia fuera, 180 = arriba, negativo = hacia dentro
POSE=dict(reposo=(18,-8,18,-8),jarra=(58,-48,58,-48),habla1=(40,140,24,30),habla2=(24,30,42,145),abre=(62,118,62,118),susto=(62,168,62,168),
 barriga=(34,-78,34,-78),senala_d=(30,-30,78,96),senala_i=(78,96,30,-30),mano_pecho=(20,0,34,-118),plan=(34,-112,34,-112),arriba=(112,165,112,165),cara=(48,186,48,186),pregunta=(20,-10,48,150),empuja=(30,-100,84,92),cristal=(38,172,38,172),dedo_d=(34,-60,70,100),tu_i=(48,64,34,-60),tu_d=(34,-60,48,64),nervios=(40,-120,40,-120))
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def eout(x): x=min(1,max(0,x)); return 1-(1-x)**4
def muelle(x): return 1 if x>1.2 else 1-math.exp(-7*max(0,x))*math.cos(11*max(0,x))
def pose_en(ac,t,voz):
    ks=ac['_k']; i=max([j for j,(a,_) in enumerate(ks) if a<=t] or [0]); p=np.array(POSE[ks[i][1]],float)
    if i: q=np.array(POSE[ks[i-1][1]],float); p=q+(p-q)*muelle(t-ks[i][0])
    f=ac['_f']; m=np.array([math.sin(t*2.3+f)*3,math.sin(t*3.1+f)*6,math.sin(t*2.1+f+2)*3,math.sin(t*2.9+f+1)*6]); b=voz*np.array([5,16,5,16])*np.array([1,math.sin(t*9+f),1,math.cos(t*8+f)]); return p+m+b
def sombra(fr,x,y,rx,ry,al=.55):
    x0,x1,y0,y1=max(0,int(x-rx*1.5)),min(W,int(x+rx*1.5)),max(0,int(y-ry*1.6)),min(H,int(y+ry*1.6))
    if x1<=x0 or y1<=y0: return fr
    d=((GX[y0:y1,x0:x1]-x)/rx)**2+((GY[y0:y1,x0:x1]-y)/ry)**2; k=1-al*np.exp(-d*2.2); fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*k[:,:,None]).astype('u1'); return fr
def personaje(fr,ac,t,en,m,ojo,x,y,sc,bri=1):
    p=ac['id']; P=PJ[p]; f=ac['_f']; an=ac.get('camina')
    yaw=26*ac['_g']; lean=ac.get('inclina',0)+(P.get('vaiven',1.6))*math.sin(t*1.9+f)+en*1.2*math.sin(t*7+f); dy=-en*16*sc
    if an: ph=t*9; dy-=abs(math.sin(ph))*26*sc; lean+=4*math.sin(ph)
    if ac.get('tiembla'): x+=ac['tiembla']*math.sin(t*61+f); y+=ac['tiembla']*.6*math.cos(t*53+f)
    mv=ac.get('mueve')   # [[segundo,x,y,escala opcional],...]
    if mv:
        u=t-ac['_a0']; i=max([j for j,k in enumerate(mv) if k[0]<=u] or [0]); a=mv[i]; b=mv[min(i+1,len(mv)-1)]; k=ease((u-a[0])/max(.001,b[0]-a[0])) if u>a[0] else 0
        z=ac.get('_z',1); mx,my=a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k; e0=ac.get('escala',1.); sa,sb=(a[3] if len(a)>3 else e0),(b[3] if len(b)>3 else e0); x+=(mx-ac['x'])*z; y+=(my-ac['y'])*z; sc*=(sa+(sb-sa)*k)/e0
        if ac.get('anda') and 0<k<1: dy-=abs(math.sin(t*9))*26*sc; lean+=4*math.sin(t*9)
    if ac.get('giro'):   # [[segundo,grados],...] gira sobre su centro
        g=ac['giro']; u=t-ac['_a0']; i=max([j for j,k in enumerate(g) if k[0]<=u] or [0]); a=g[i]; b=g[min(i+1,len(g)-1)]; k=ease((u-a[0])/max(.001,b[0]-a[0])) if u>a[0] else 0; an=a[1]+(b[1]-a[1])*k; lean+=an; Lq=1.2*PX*sc; x-=math.sin(rad(an))*Lq; y-=(1-math.cos(rad(an)))*Lq
    if ac.get('_host'):   # pegado a otro personaje
        hx,hy,hl,hs=ac['_host']['_tr']; q=rad(hl); ddx,ddy=ac['pegado'][1]*hs,ac['pegado'][2]*hs-1.2*PX*hs; x=hx+math.cos(q)*ddx-math.sin(q)*ddy; y=hy+1.2*PX*hs+math.sin(q)*ddx+math.cos(q)*ddy; lean+=hl
    v=ac.get('vuelo')
    if v:   # [inicio, dura, x fin, y fin, altura, escala fin]
        k=min(1,max(0,(t-ac['_a0']-v[0])/v[1])); x+=(v[2]-ac['x'])*k; y+=(v[3]-ac['y'])*k*k-v[4]*4*k*(1-k); sc*=1+(v[5]/ac['escala']-1)*k; lean+=-34*math.sin(math.pi*k)
        if k>=1: b=t-ac['_a0']-v[0]-v[1]; dy-=40*sc*abs(math.sin(b*14))*math.exp(-b*6)
    if ac.get('embiste'): b=(t-ac['_a0']-ac['embiste'][0])/.45; x+=ac['embiste'][1]*(math.sin(math.pi*b) if 0<b<1 else 0)
    if ac.get('remolino') is not None and ac['remolino']<t-ac['_a0']<ac.get('remolino_fin',99): q=t*34; x+=46*sc*math.sin(q); lean+=20*math.sin(q*.7); yaw=60*math.sin(q)
    if ac.get('salta') is not None:
        u=t-ac['_a0']-ac['salta']
        if 0<u<.5: dy-=130*sc*math.sin(math.pi*u/.5)
    if ac.get('suelo'): fr=sombra(fr,x,ac['suelo'],P.get('ancho',.75)*PX*sc,34*sc/.4)
    sq=(1+.007*math.sin(t*2.6+f))*(1+.022*en); cy=y+dy
    if P.get('llama'): sq=1+.05*math.sin(t*11)+.03*math.sin(t*23.7); lean+=3*math.sin(t*5.3)+1.5*math.sin(t*13)
    ac['_tr']=(x,cy,lean,sc)
    fr=cuerpo(fr,cabeza(p,m,ojo),x,cy,sc,yaw,-en*11,lean,sq,bri)
    if P.get('brazos'):
        po=pose_en(ac,t,en); sx,sz=P['brazos']; L=P.get('largo',(.54,.0)); piv=(810,457.7); bx,by=x,cy+1.2*PX*sc; a=rad(lean)
        U,(ux,uy)=recorte(P.get('piel',p)+'_upper'); Fo,(fx,fy)=recorte(P.get('piel',p)+'_fore')
        if bri!=1: U,Fo=[np.dstack([cv2.convertScaleAbs(q[:,:,:3],alpha=float(bri)),q[:,:,3]]) for q in(U,Fo)]
        for k,s in((0,-1),(1,1)):
            rx,ry=s*sx*PX*sc,(-(sz+.1)-1.2)*PX*sc; o=(bx+math.cos(a)*rx-math.sin(a)*ry+yaw*.35*sc,by+math.sin(a)*rx+math.cos(a)*ry)
            au,af=-s*po[2*k]+lean,-s*po[2*k+1]+lean; fr=capa(fr,U,afin((piv[0]-ux if s<0 else piv[0]-ux,piv[1]-uy),o,au,sc,s>0)); e=(o[0]-math.sin(rad(au))*L[0]*PX*sc,o[1]+math.cos(rad(au))*L[0]*PX*sc); fr=capa(fr,Fo,afin((piv[0]-fx,piv[1]-fy),e,af,sc,s>0))
    return fr
@lru_cache(30)
def fondo_im(n,blur,tint):
    im=cv2.imread(f'{D}/fondos/{n}.jpg'); im=cv2.resize(im,(1240,2204),interpolation=cv2.INTER_CUBIC)
    if blur: q=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); im=cv2.resize(cv2.GaussianBlur(q,(0,0),blur/4),(1240,2204),interpolation=cv2.INTER_CUBIC)
    if tint: im=np.dstack([cv2.convertScaleAbs(im[:,:,i],alpha=tint[i]) for i in range(3)])
    return im
def fondo(n,x,y,z,blur,tint):
    im=fondo_im(n,blur,tint); s=z*W/1240; return cv2.warpAffine(im,np.float32([[s,0,W/2-x*1240*s],[0,s,H/2-y*2204*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
@lru_cache(4)
def flores(tint):
    im=pm(cv2.imread(D+'/fondos/fg.webp',-1)); im=cv2.GaussianBlur(cv2.copyMakeBorder(im,60,60,0,0,cv2.BORDER_CONSTANT),(0,0),9); return np.dstack([cv2.convertScaleAbs(im[:,:,i],alpha=(tint or(1,1,1))[i]*.92) for i in range(3)]+[im[:,:,3]])
FB=D+'/fuentes/Montserrat.ttf'
@lru_cache(None)
def fuente(sz,w=900): f=ImageFont.truetype(FB,sz); f.set_variation_by_axes([w]); return f
def tocv(im): return pm(cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA))
@lru_cache(60)
def cap(ws,hi):
    im=Image.new('RGBA',(W,330)); d=ImageDraw.Draw(im); F=fuente(74); ls=[[]]
    for w in ws:
        if ls[-1] and d.textlength(' '.join(ls[-1]+[w]),F)>880: ls.append([])
        ls[-1].append(w)
    i=0; y=165-len(ls)*46
    for l in ls:
        x=(W-d.textlength(' '.join(l),F))/2
        for w in l: d.text((x,y+5),w,font=F,fill=(0,0,0,150),stroke_width=13,stroke_fill=(0,0,0,90)); d.text((x,y),w,font=F,fill=(255,214,40) if i==hi else (255,255,255),stroke_width=9,stroke_fill=(28,8,20)); x+=d.textlength(w+' ',F); i+=1
        y+=92
    return tocv(im)
def over(fr,sp,x,y,sc=1,al=1):
    if al<1: sp=cv2.convertScaleAbs(sp,alpha=al)
    h,w=sp.shape[:2]; return capa(fr,sp,np.float64([[sc,0,x-w*sc/2],[0,sc,y-h*sc/2]]))
@lru_cache(None)
def rotulo(txt,sz,col=(255,214,60),st=13,w=900):
    F=fuente(sz,w)
    while F.getlength(txt)>W-90: sz-=4; F=fuente(sz,w)
    im=Image.new('RGBA',(W,sz*2+40)); d=ImageDraw.Draw(im); x=(W-F.getlength(txt))/2; d.text((x,28),txt,font=F,fill=(0,0,0,120),stroke_width=st+4,stroke_fill=(0,0,0,90)); d.text((x,20),txt,font=F,fill=col,stroke_width=st,stroke_fill=(70,5,30)); return tocv(im)
@lru_cache(None)
def etiqueta(s,col):
    F=fuente(60); w=int(F.getlength(s))+90; im=Image.new('RGBA',(w+20,150)); d=ImageDraw.Draw(im); d.rounded_rectangle((14,20,w+14,136),58,fill=(0,0,0,110)); d.rounded_rectangle((10,10,w+10,126),58,fill=col,outline=(255,255,255),width=6); d.text((55,30),s,font=F,fill=(255,255,255)); return tocv(im)
yy,xx=np.mgrid[0:H,0:W].astype('f4'); VIG=np.dstack([((1-.42*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.25-.25,0,1)**1.5)*255).astype('u1')]*3)
def acabado(fr,sat=1.12):
    b=cv2.resize(fr,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(cv2.subtract(b,(150,150,150,0)),(0,0),12); fr=cv2.addWeighted(fr,1,cv2.resize(b,(W,H)),.9,0)
    g=cv2.cvtColor(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); return cv2.multiply(cv2.addWeighted(fr,sat,g,1-sat,0),VIG,scale=1/255)
class Episodio:
    def __init__(s,ruta,voces=None):
        s.E=json.load(open(ruta)); s.id=os.path.splitext(os.path.basename(ruta))[0]; s.dir=voces or f'/tmp/voces_{s.id}'; os.makedirs(s.dir,exist_ok=True); s.voz(); s.tiempos(); s.labios()
    def voz(s):
        n=0
        for e in s.E['escenas']:
            for l in e.get('lineas',[]):
                P=PJ[l['quien']]; v=P['voz']; h=hashlib.md5((l['texto']+str(l.get('vel'))+str(v)).encode()).hexdigest()[:8]; l['_w']=f'{s.dir}/{n:02d}_{h}.wav'; n+=1
                if not os.path.exists(l['_w']): import voz; voz.linea(l['texto'],v['sid'],l['_w'],l.get('vel',v.get('vel',1)),v.get('tono',1),v.get('fx',''))
                w=wave.open(l['_w']); l['_d']=w.getnframes()/48000
    def tiempos(s):
        t=0; s.CT=[]
        for i,e in enumerate(s.E['escenas']):
            e['_a']=t; u=t+e.get('antes',.25)
            for l in e.get('lineas',[]):
                u+=l.get('espera',0); l['_t']=u; ws=l.get('sub',l['texto']).split(); trozos=[]; c=[]
                for w in ws:
                    c.append(w)
                    if len(' '.join(c))>=17 or w[-1] in '.!?…' or w.endswith(','): trozos.append(c); c=[]
                if c:
                    if trozos and len(c)==1 and trozos[-1][-1][-1] not in '.!?': trozos[-1]+=c
                    else: trozos.append(c)
                tot=sum(len(' '.join(c))+2 for c in trozos); a=u
                for c in trozos:
                    d=l['_d']*(len(' '.join(c))+2)/tot; L=sum(len(w)+1 for w in c); b=a; tt=[]
                    for w in c: tt.append(b); b+=d*(len(w)+1)/L
                    s.CT.append([a,a+d,tuple(c),tt]); a+=d
                u+=l['_d']+l.get('pausa',.18)
            t=max(u+e.get('despues',.2),t+e.get('min',0)); e['_b']=t
            for j,ac in enumerate(e.get('actores',[])):
                ac['_f']=j*2.1+i; ac['_a0']=e['_a']; ac['_g']={'izq':-1,'der':1}.get(ac.get('mira'),0)*1.; ks=[(e['_a']-2,ac.get('pose','reposo'))]
                for g in ac.get('gestos',[]): ks.append((e['_a']+g[0],g[1]))
                if not ac.get('gestos'):
                    for l in e.get('lineas',[]):
                        if l['quien']==ac['id'] and ac.get('pose','reposo')=='reposo':
                            q=l['_t']; k=0
                            while q<l['_t']+l['_d']-.3: ks.append((q,('habla1','habla2')[(k+j)%2])); q+=.95; k+=1
                            ks.append((l['_t']+l['_d']+.1,'reposo'))
                ac['_k']=ks
            if i+1<len(s.E['escenas']) or 1:
                for c in s.CT:
                    if c[0]<t: c[1]=min(max(c[1],c[1]),t)
        for a,b in zip(s.CT,s.CT[1:]): a[1]=min(a[1]+.3,b[0]) if b[0]-a[1]<.3 else a[1]+.3
        for c in s.CT:
            for e in s.E['escenas']:
                if c[0]<e['_b']<c[1]: c[1]=e['_b']
        s.fin=t; s.T=t+s.E.get('cartela',{}).get('dura',4.2)
    def labios(s):
        s.LS={}
        for e in s.E['escenas']:
            for l in e.get('lineas',[]):
                w=wave.open(l['_w']); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; n=1600; L=[]
                for i in range(0,len(x),n):
                    c=x[max(0,i-400):i+n+400]; F=abs(np.fft.rfft(c*np.hanning(len(c)))); q=np.fft.rfftfreq(len(c),1/48000); L.append((np.sqrt((c**2).mean()),F[(q>200)&(q<550)].sum(),F[(q>550)&(q<1100)].sum(),F[(q>1600)&(q<3000)].sum()))
                L=np.array(L); r=L[:,0]/np.percentile(L[:,0],92); o=[]
                for a,(z,lo,mi,hi) in zip(r,L): o.append('X' if a<.16 else 'E' if a<.42 else ('W' if a>.9 else 'A') if mi>lo*1.05 else ('E' if a<.7 else 'A') if hi>lo*.55 else 'O')
                for i in range(0,len(o)-1,2): o[i+1]=o[i]
                for i,m in enumerate(o): s.LS[int(l['_t']*FPS)+i]=(l['quien'],m,min(1,r[i]))
    def habla(s,f,p): q=s.LS.get(f); return (q[1],q[2]) if q and q[0]==p else ('X',0)
    def energia(s,f,p): return sum(s.habla(f+i,p)[1]*w for i,w in((-3,.1),(-2,.2),(-1,.25),(0,.25),(1,.2)))
    def mesa(s,fr,e):
        y=e['encimera']; c=np.array(e.get('color_encimera',[70,62,120]),float); g=np.clip((GY[y:]-y)/(H-y),0,1); n=.94+.06*np.sin(GX[y:]*.006+3*np.sin(GY[y:]*.05)); fr[y:]=np.minimum(255,c*((1.25-.75*g)*n)[:,:,None]).astype('u1'); cv2.rectangle(fr,(0,y),(W,y+16),tuple(int(v) for v in np.minimum(255,c*1.9)),-1); return fr
    def luces(s,fr,e,u,t,z):
        """ambiente: luz general (1 = normal). brillo: [[x,y,radio,fuerza,desde,hasta],...] luz calida que tiembla"""
        q=8; a=e.get('ambiente',1); g=np.full((H//q,W//q,3),(a*1.15,a,a*.92),'f4')
        for b in e.get('brillo',[]):
            d,h=(b[4:]+[-1,1e9][len(b)-4:])[:2]
            if not d<=u<h: continue
            k=b[3]*min(1,(u-d)/.35 if d>0 else 1)*(1+.05*math.sin(t*11)+.03*math.sin(t*23.7)); x,y=540+(b[0]-540)*z,960+(b[1]-960)*z
            g+=(k*np.exp(-((GX[::q,::q]-x)**2+(GY[::q,::q]-y)**2)/(b[2]*z)**2))[:,:,None]*np.float32([.50,.82,1.12])
        g=cv2.resize(np.clip(g*128,0,255).astype('u1'),(W,H),interpolation=cv2.INTER_LINEAR); return cv2.multiply(fr,g,scale=1/128)
    def escena(s,e,f,t):
        u=t-e['_a']; d=e['_b']-e['_a']; F=e.get('fondo','altar'); tint=tuple(e['tinte']) if e.get('tinte') else None; cam=e.get('camara','acerca'); k=ease(u/d)
        z=1+(.07*k if cam=='acerca' else .07*(1-k) if cam=='aleja' else 0); sh=(0,0)
        if cam=='golpe': z=.84+.2*eout(u/.28)+.03*k
        am=e.get('sacude',0)*(max(0,1-u*2.2) if not e.get('sacude_todo') else 1); sh=(am*math.sin(f*2.9),am*math.cos(f*3.7))
        bz=e.get('bz',1.5 if e.get('blur',14) else 1.0); fr=fondo(F,e.get('bx',.5),e.get('by',.44 if bz>1.2 else .5),bz*(1+(z-1)*.5),e.get('blur',14),tint)
        if e.get('tablero'): fr=s.mesa(fr,dict(encimera=e['tablero'],color_encimera=e.get('color_tablero',[120,150,185])))
        for ac in e.get('actores',[]):
            if u<ac.get('entra',-1) or u>=ac.get('hasta',1e9): continue
            m,_=s.habla(f,ac['id']); en=s.energia(f,ac['id']); b=(t+ac['_f']*1.7)%3.4; ojo='blink' if b<.13 and t>1.2 else None
            if not ojo and ac.get('ojos')=='lado' and (u%2.2)>.9: ojo='gL'
            if ac.get('ojos')=='cerrados': ojo='blink'
            if ac.get('boca') and m=='X': m=ac['boca']
            if ac.get('bocas') and m=='X': m=([k[1] for k in ac['bocas'] if k[0]<=u] or ['X'])[-1]   # [[segundo,boca],...]
            ac['_z']=z
            if ac.get('pegado'): ac['_host']=[q for q in e['actores'] if q['id']==ac['pegado'][0]][0]
            sc=ac.get('escala',1.0)*z; x0,y0=ac.get('x',540),ac.get('y',1010)
            if ac.get('desde') is not None: x0=ac['desde']+(x0-ac['desde'])*ease(u/ac.get('tarda',1.2)); ac['camina']=u<ac.get('tarda',1.2)
            if ac.get('delante') and e.get('encimera'): fr=s.mesa(fr,e)
            if ac.get('suelo'): ac['suelo']=ac.setdefault('_s0',ac['suelo']); ac['suelo']=960+(ac['_s0']-960)*z+sh[1]
            fr=personaje(fr,ac,t,en,m,ojo,540+(x0-540)*z+sh[0],960+(y0-960)*z+sh[1],sc,ac.get('luz',1))
            if ac.get('remolino') is not None and ac['remolino']<u<ac.get('remolino_fin',99):
                a=int(540+(ac.get('x')-540)*z); b=int(960+(ac.get('y')-960)*z); w,h=int(420*sc/.5),int(520*sc/.5); q=fr[max(0,b-h):b+h,max(0,a-w):a+w]; q[:]=cv2.blur(q,(75,5))
                for j in range(7): yy_=b+int((j-3)*h/4.2+14*math.sin(t*20+j)); cv2.ellipse(fr,(a,yy_),(int(w*(.52+.05*j)),26),0,(t*900+j*70)%360,(t*900+j*70)%360+110,(225,240,255),7,cv2.LINE_AA)
        if e.get('flores'):
            q=flores(tuple(e['tinte_flores']) if e.get('tinte_flores') else None); g=1.75*z; fr=capa(fr,q,np.float64([[g,0,W/2-g*q.shape[1]/2+e.get('fx',0)+6*math.sin(t*.9)],[0,g,H-e.get('fy',430)*z-g*190]]))
        if e.get('encimera') and not any(q.get('delante') and q.get('entra',-1)<=u<q.get('hasta',1e9) for q in e['actores']): fr=s.mesa(fr,e)
        if e.get('sal'):   # [inicio, fin, x, y arriba, y abajo] granos que caen
            a,b,sx,y0,y1=e['sal']
            for i in range(int((b-a)*70)):
                q=u-a-i/70
                if 0<q<.5: yy_=y0+900*q*q*2.2+120*q
                else: continue
                if yy_<y1: cv2.circle(fr,(int(540+(sx+((i*37)%41-20)*(1+q)-540)*z),int(960+(yy_-960)*z)),4+(i%3),(255,255,255),-1,cv2.LINE_AA)
        if e.get('ambiente') is not None or e.get('brillo'): fr=s.luces(fr,e,u,t,z)
        fr=acabado(fr,1.16 if cam=='golpe' else 1.1)
        if e.get('apagon') is not None and u>e['apagon']: k=min(.36,.22+.08*(u-e['apagon'])); fr=np.dstack([cv2.convertScaleAbs(fr[:,:,i],alpha=k*c) for i,c in enumerate((2.0,1.1,.8))])
        if e.get('rotulo'): q=u-e.get('rotulo_desde',0); a=min(1,q/.25,max(0,(e.get('rotulo_dura',2.4)-q)/.25)); fr=over(fr,rotulo(e['rotulo'],e.get('rotulo_t',84),tuple(e.get('rotulo_col',(255,255,255))),11),W/2,e.get('rotulo_y',330),.8+.2*eout(q/.3),a) if a>0 else fr
        if e.get('titulo') and s.E.get('gancho') and u<2.6: a=1 if u<2.35 else (2.6-u)/.25; r=1+.06*math.sin(math.pi*min(1,u/.35)); fr=over(fr,rotulo(s.E['gancho'].upper(),112),W/2,255,r,a); fr=over(fr,rotulo(s.E.get('bajo_gancho') or s.E['serie']+', '+s.E['titulo'].split(':')[0].lower(),46,(255,255,255),8,800),W/2,368,1,a)
        elif e.get('titulo') and u<2.6: a=1 if u<2.35 else (2.6-u)/.25; r=.75+.25*eout(u/.3); fr=over(fr,rotulo(s.E['serie'].upper(),112),W/2,255,r,a); fr=over(fr,rotulo(s.E['titulo'],54,(255,255,255),9,800),W/2,372,r,a)
        if e.get('flash'): a=max(0,1-u*4.5); fr=cv2.addWeighted(fr,1-a,np.full_like(fr,255),a,0) if a else fr
        if e.get('funde'): a=min(1,max(0,(u-d+.35)/.35)); fr=cv2.convertScaleAbs(fr,alpha=1-a) if a else fr
        return fr
    def cartela(s,f,t):
        C=s.E['cartela']; u=t-s.fin; out=[]; z=min(1,C.get('dura',4.2)/(3.6 if C.get('sobre') else 4.2))  # cartela corta: todo entra antes
        if C.get('sobre'):   # final sobre la ultima escena, sin cartela partida
            fr=s.escena(s.E['escenas'][-1],f,t); k=lambda a:eout((u-a)/.3)
            for a,x,sz,y in((.3*z,C.get('texto','FIN'),130,125),(.9*z,C.get('pregunta'),62,240)):
                for j,z_ in enumerate((x or '').split('\n')):
                    if z_ and u>a: fr=over(fr,rotulo(z_,sz,(255,214,60) if sz>100 else (255,255,255),11),W/2,y+j*78,.8+.2*k(a),min(1,(u-a)/.25))
            if u>1.6*z: fr=over(fr,etiqueta(C.get('seguir','Síguenos para saber más'),(225,20,70)),W/2,1500,(.7+.3*k(1.6*z))*(1+.02*math.sin(u*6)))
            return fr
        for k,ac in enumerate(C['actores']):
            ac.setdefault('_f',k*2.); ac.setdefault('_g',0); ac.setdefault('_k',[(0,ac.get('pose','reposo'))]); b=(t+k*1.7)%3.4
            tn=tuple(ac['tinte']) if ac.get('tinte') else None; q=fondo(ac.get('fondo','altar'),ac.get('bx',.5),.44,1.5,16,tn); q=personaje(q,ac,t,0,ac.get('boca','X'),'blink' if b<.13 else None,ac.get('x',540),(660,1600)[k],ac.get('escala',.84)*(1+.02*u)); out.append(acabado(q))
        fr=out[0]
        if len(out)>1:
            y=lambda x:960+(x-540)*.12; M=np.zeros((H,W),'u1'); cv2.fillPoly(M,[np.array([[0,int(y(0))],[W,int(y(W))],[W,H],[0,H]])],255); fr=cv2.copyTo(out[1],M,fr); cv2.line(fr,(0,int(y(0))),(W,int(y(W))),(255,255,255),14,cv2.LINE_AA)
        r=min(1,.01+eout((u-.7*z)/.25)); cs=((214,120,10),(150,10,45)); et=C.get('etiquetas')
        if et: a,b=etiqueta(et[0],cs[0]),etiqueta(et[1],cs[1]); fr=over(fr,a,a.shape[1]/2+30,215,r); fr=over(fr,b,W-b.shape[1]/2-30,1800,r)
        if C.get('pregunta'): fr=over(fr,rotulo(C['pregunta'],66,(255,255,255),11),W/2,1095,r)
        if u>1.4*z: fr=over(fr,rotulo(C.get('texto','CONTINUARÁ...'),108),W/2,985,.7+.3*eout((u-1.4*z)/.25))
        sg=C.get('seguir','Síguenos para saber más')
        if sg and u>1.8*z: q=etiqueta(sg,(225,20,70)); fr=over(fr,q,W/2,1215,(.7+.3*eout((u-1.8*z)/.25))*(1+.025*math.sin(u*7)))
        a=max(0,1-u*6); return cv2.addWeighted(fr,1-a,np.full_like(fr,255),a,0) if a else fr
    def cuadro(s,f):
        t=f/FPS
        if t>=s.fin: fr=s.cartela(f,t)
        else: e=[e for e in s.E['escenas'] if e['_a']<=t+1e-6][-1]; fr=s.escena(e,f,t)
        for a,b,ws,tt in s.CT:
            if a<=t<b: hi=max([i for i,u in enumerate(tt) if u<=t] or [0]); p=min(1,(t-a)/.13); fr=over(fr,cap(ws,hi),W/2,1420,.8+.2*p+.06*math.sin(math.pi*p))
        return fr
def tramo(ep,a,b,o):
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709 -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}',shell=True,stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(ep.cuadro(f).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=='__main__':
    ep=Episodio(sys.argv[1]); print('duración',round(ep.T,2),'escenas',[round(e['_a'],2) for e in ep.E['escenas']],round(ep.fin,2))
    if sys.argv[2]=='--fotos':
        T=[float(x) for x in sys.argv[3:]] or [(e['_a']+e['_b'])/2 for e in ep.E['escenas']]+[ep.T-.4]; ims=[cv2.resize(ep.cuadro(int(t*FPS)),(432,768),interpolation=cv2.INTER_AREA) for t in T]; n=6; ims+=[np.zeros_like(ims[0])]*((-len(ims))%n); cv2.imwrite('/tmp/fotos.jpg',np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]),[1,88]); print('/tmp/fotos.jpg')
    else:
        o=sys.argv[2]; N=int(ep.T*FPS); S.mezcla(ep,'/tmp/mix.wav'); m=[int(e['_a']*FPS) for e in ep.E['escenas']]; c=min(m,key=lambda x:abs(x-N/2)); pid=os.fork()
        if pid==0: tramo(ep,0,c,'/tmp/t0.mp4'); os._exit(0)
        tramo(ep,c,N,'/tmp/t1.mp4'); assert os.waitpid(pid,0)[1]==0
        open('/tmp/t.txt','w').write("file '/tmp/t0.mp4'\nfile '/tmp/t1.mp4'\n"); subprocess.run(f'ffmpeg -y -v error -f concat -safe 0 -i /tmp/t.txt -i /tmp/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -c:a aac -b:a 192k -movflags +faststart -t {ep.T:.2f} {o}',shell=True,check=True); print('ok',o)
