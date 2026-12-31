from lib import *
FPS=24; TL=json.load(open('tl.json')); LL={l['k']:l for l in TL['L']}; t0=lambda k:LL[k]['t']; t1=lambda k:LL[k]['t']+LL[k]['d']; T=TL['T']
E3=lambda x:0 if x<=0 else 1 if x>=1 else x*x*(3-2*x)
mix=lambda a,b,p:np.array(a,float)*(1-p)+np.array(b,float)*p
def amp(k,t):
    l=LL[k];q=t-l['t']
    if not 0<=q<l['d']: return 0
    a=l['a'];i=q*24;j=min(len(a)-1,int(i));return a[j]*(1-i%1)+a[min(len(a)-1,j+1)]*(i%1)
def boca(quien,t):
    m=max((amp(l['k'],t) for l in TL['L'] if l['k'][0]==quien),default=0); f=int(t*12)
    return ('X' if m<.12 else 'E' if m<.32 else ('A','O')[f%2] if m<.62 else ('W','A','W')[f%3]),m
blink=lambda t,o:1 if (t+o)%2.7<.11 else 0
def monta(w,h,sm,ad):
    global s,H,L,N,PF,MH
    s=prepara(w,h,sm); s.cycles.adaptive_threshold=ad
    H=Actor(huevo,dict(susto=(e(lid=74,low=66,brow=(.12,-.02,.14),pupil=.62),-.10),culpa=(e(lid=46,brow=(.14,-.09,.03),roll=12,pupil=.85),-.12),feliz=(e(lid=44,brow=(.05,-.02,.06)),.16)),(.90,.62,.43),pie=(.75,.12,.10))
    L=Actor(leche,dict(serio=(e(lid=28,brow=(-.12,.06,-.05),roll=-12),-.08),dolida=(e(lid=50,brow=(.13,-.09,.03),roll=12),-.15),furia=(e(lid=66,low=60,brow=(-.12,.09,.04),pupil=.62),-.10)),(.90,.92,.95),pie=(.05,.25,.70))
    N=Actor(harina,dict(coqueta=(e(lid=12,brow=(.02,.07,.05),roll=-4),.16)),(.90,.80,.62),pie=(.70,.10,.08))
    pb=mat('polvo',(.98,.97,.94),.95,emit=.25); rg=np.random.default_rng(5); PF=[]
    for i in range(80):
        a=rg.uniform(0,6.28); o=ell((0,0,0),(1,1,1),pb,n=16); PF.append((o,np.array([math.cos(a)*rg.uniform(1.2,4.2),math.sin(a)*rg.uniform(.8,2.6),rg.uniform(.6,5.2)]),rg.uniform(.22,.62),rg.uniform(0,.16)))
    b0=set(s.objects)
    for i in range(34):
        x=rg.uniform(-.75,.75); z=rg.uniform(-.2,.98)
        if abs(abs(x)-.29)<.27 and -.32<z<.42: continue
        y=H.F.y(x,z)
        if y: ell((x,y+.01,z),(rg.uniform(.07,.17),.035,rg.uniform(.05,.12)),pb,n=12)
    ell((0,0,.93),(.42,.40,.20),pb,n=20); MH=[o for o in s.objects if o not in b0]; grupo(MH,H.r)
CORTE=lambda:[('wide',0),('L1',t0('L1')-.06),('H2',t0('H2')-.06),('L2',t0('L2')-.05),('resbala',t1('L2')+.12),('H3',t0('H3')-.02),('L3',t0('L3')-.08),('H4',t0('H4')-.22),('L5',t0('L5')-.12),('suelta',t0('H5')-.06),('cae',t0('H5')+.62),('N',t0('N1')-.55),('L6',t0('L6')-.05),('fin',t1('L6')+.06)]
def estado(t):
    C=CORTE(); P=[c for c in C if c[1]<=t][-1][0]; tr=t1('L2')+.16; rs=E3((t-tr)/.10); ts=t0('H5')-.02; caida=max(0,t-ts); tp=t0('N1')-.55
    n1=.06*math.sin(t*2.3)+.04*math.sin(t*5.1); n2=.05*math.sin(t*1.9+1)+.03*math.sin(t*4.3)
    bl,ml=boca('L',t); bh,mh=boca('H',t); bn,mn=boca('N',t)
    # ---- leche
    g='serio' if t<t0('L3')-.1 else 'dolida' if t<t0('L5')-.35 else 'furia'
    lean=16+3*math.sin(t*2)+5*ml; ly=.75
    if P in('L6',): lean=24+6*ml
    tem=.05*math.sin(t*38) if P in('L5',) else 0
    L.cuerpo((tem+.10*math.sin(t*1.7),ly,1.95),(lean,3*math.sin(t*1.7),4+5*math.sin(t*1.3)),1+.07*ml-.03*math.sin(t*3)); L.cara(g,bl,blink(t,.4),(.1*math.sin(t),-1 if t<t0('L3')-.1 or t>t0('L5') else -.7))
    for q in(-1,1): L.pierna(q,(q*.4,0,-1.45),(q*.45,.55,.13))
    # mano que aguanta
    hz=-.75-.62*rs; hand_=np.array([.95+.05*math.sin(t*3),-.85,hz+.05*math.sin(t*6.5)])
    if caida>0: hl=mix(hand_,(1.35,-1.0,.35),E3(caida/.16)); 
    else: hl=hand_
    if P=='L6': hl=np.array([1.0,-1.05,.1+.35*abs(math.sin(t*11))])
    L.brazo(1,(.80,-.1,-.2),hl,(.35,-.3,.25),dir=(0,-.3,1) if caida>0 else (0,0,-1))
    hip=(-1.0+.0*t,-.25,.95); 
    if P in('L1',) : k=E3((t-t0('L1'))/.18); m_=mix(hip,(-1.0,-1.35,.75+.2*math.sin(t*9)),k); d_=(.35,-1,-.6)
    elif P=='L2': m_=(-1.55,-.6,1.1+.15*ml); d_=(-.5,-.4,.7)
    elif P=='L3': k=E3((t-t0('L4')+.1)/.2); m_=mix((-1.5,-.7,1.7+.25*ml),(-.45,-1.15,.62),k); d_=(-.4,-.4,1) if k<.5 else (1,-.2,.1)
    elif P in('L5','suelta','cae'): m_=(-1.5,-.7,2.9+.12*math.sin(t*30)); d_=(-.2,-.2,1)
    elif P=='L6': m_=(-.9,-1.7,1.0+.25*math.sin(t*16)); d_=(.3,-1,-.9)
    else: m_=hip; d_=(1,-.3,0)
    L.brazo(-1,(-.80,-.1,-.2),m_,(-.5,-.05,-.15),dir=d_)
    # ---- huevo
    CX=0.
    viol=1.6 if P in('wide','resbala') else 1.; th=viol*(9*math.sin(t*3.6)+3*math.sin(t*8.1))+(14*math.exp(-3*(t-tr))*math.sin((t-tr)*16) if t>tr else 0)
    if t<tp:
        a=D(th); hp=hand_; cen=np.array([hp[0]-.80*math.cos(a)+2.25*math.sin(a)*-1,-1.05,hp[2]-2.25*math.cos(a)+.80*math.sin(a)]); rx=-14; esc=1
        if caida>0: cen=cen+np.array([0,-1.3*min(1,caida/.8),-(1.0*caida+(5.75-(tp-ts))/(tp-ts)**2*caida**2)]); rx=-14-60*min(1,caida/.6)*(1 if P!='N' else 0)
        CX=cen[0]*.75; cen[2]=max(cen[2],-9.2); gh='susto' if t<t0('H4')-.3 or t>t0('L5')+.1 else 'culpa'
        gz=(.15,1) if gh=='susto' else ((.9,-.2) if (t-t0('H4'))<.75 else (-.2,.9)); H.cuerpo(cen,(rx,th,6*math.sin(t*2)),1+.10*mh+(.12 if caida>0 else 0)); H.cara(gh,bh if caida==0 and not(P=='resbala' and t<tr+.45) else 'W',blink(t,1.6) if gh!='susto' else 0,gz)
        M=lambda p:np.array(H.M@Vector(p))
        H.brazo(1,(.75,-.1,.1),hp if caida==0 else M((1.1,-.3,1.25+.2*math.sin(t*25))),(.22,-.1,0),dir=(0,.1,1))
        fl=t*(17 if P in('wide','resbala') or caida>0 else 8); H.brazo(-1,(-.8,-.1,0),M((-1.45+.15*math.sin(fl),-.4,.65+.45*math.sin(fl))) if gh=='susto' else M((-.35,-.98,-.62)),(-.15,-.1,-.35))
        for q in(-1,1): H.pierna(q,(q*.35,0,-1.1),M((q*.45+.25*math.sin(fl*.9+q),-.25+.35*math.cos(fl*.9+q*1.5),-2.0+.18*math.sin(fl+q))),(q*.18,-.25,0),(35+20*math.sin(fl),th,q*18))
        if P=='resbala' or caida>0: pass
    else:
        q=t-tp; hund=E3((t-t1('L6')-.12)/.55); z=-9.0+.35*math.exp(-6*q)*math.sin(q*22)-1.25*math.sin(min(1,hund)*math.pi/2)
        gh='susto' if q<.75 or t>t0('L6')+.15 else 'feliz'; H.cuerpo((.05,-3.1+1.75*E3(hund*1.6),z),(0,5*math.sin(t*2.2),0),1+.14*math.exp(-7*q)*math.cos(q*24)); H.cara(gh,'X' if gh=='feliz' else('O' if t>t0('L6') else 'E'),blink(t,.9),(0,.0) if q<.75 else ((.0,-1) if gh=='feliz' else (0,1)))
        M=lambda p:np.array(H.M@Vector(p)); sub=E3((q-.3)/.3)
        for w in(-1,1): H.brazo(w,(w*.8,-.1,0),M((w*1.35,-.4,.7*(1-sub)+.0)) if hund<.05 else M((w*.95,-.5,.35)),(w*.15,-.1,-.2)); H.pierna(w,(w*.3,0,-1),(w*.4,-3.3,-12),(0,0,0))
    for o in MH: o.hide_render=t<tp
    # ---- harina
    nx=3*math.sin(t*2.4)+4*mn; N.cuerpo((0,-3.2,-11.83),(0,nx,3*math.sin(t*1.8)),1+.06*mn-(.10*math.exp(-6*max(0,t-tp))*math.cos((t-tp)*22) if t>tp else 0),1.38); N.cara('coqueta',bn,blink(t,2.1),(0,.95))
    for w in(-1,1): N.pierna(w,(w*.55,0,-1.5),(w*.8,-3.45,-13.85),(0,0,0),(0,0,w*14)); N.brazo(w,(w*1.05,-.2,-.1),np.array([w*(1.55+.05*math.sin(t*3)),-4.0,-9.7-.6*(0 if t>tp else 1)]) if w<0 else np.array([2.3,-4.1,-10.5+.25*math.sin(t*5)]),(w*.7,-.4,-.3),dir=(-w*.8,-.2,.7))
    # ---- polvo
    q=t-tp
    for o,v,r,d in PF:
        u=(q-d+.04)/1.5
        if 0<u<1: o.hide_render=False; p=np.array([0,-3.5,-9.6])+v*(1-math.exp(-4*u))*1.05+np.array([0,0,-1.6*u*u]); o.location=p; k=r*min(1,u*7)*(1-u)**.8*1.25; o.scale=(k,k,k)
        else: o.hide_render=True
    # ---- camara
    pr=lambda k,d:E3((t-dict(C)[k])/d)
    if P=='wide': p=t/t0('L1'); camara(s,mix((2.0,-10.6,3.6),(1.7,-10.2,3.4),p)+[n1,0,n2],mix((.1,-1,-1.2),(.1,-1,-1.1),p),43,-4+2*n1)
    elif P in('L1','L2'): camara(s,(.5+n1,-6.6 if P=='L1' else -5.6,-1.2+n2),(.05,.6,1.55),46,3)
    elif P=='H2': camara(s,(.9+n1,-6.6,.2+n2),(.1+CX,-1,-2.75),50,-4)
    elif P=='resbala': camara(s,(2.0+n1,-10.8,4.6),(.1,-1,-2.4-.5*rs),44,-5)
    elif P=='H3': camara(s,(.4+n1,-7.6+.8*pr('H3',1.2),-1.0+n2),(CX,-1,-3.25),48,3)
    elif P=='L3': camara(s,(-.3+n1,-6.4+1.5*pr('L3',2.4),-.6+n2),(.0,.6,1.75),48,-2)
    elif P=='H4': camara(s,(.2+n1,-6.6+.8*pr('H4',2.0),-1.8+n2),(CX,-1,-3.1),52,0)
    elif P=='L5': camara(s,(.2+n1,-5.4+.9*pr('L5',.7),-.2+n2),(.0,.6,1.85),44,5*math.sin(t*9))
    elif P=='suelta': camara(s,(1.6,-10.4,2.0),(.2,-1,-1.9-3.4*caida),44,-4)
    elif P=='cae': camara(s,(.6,-3.6,2.6),(.1,-2.3,-12),30+6*caida,8*caida)
    elif P=='N': sh=.25*math.exp(-5*q); camara(s,(.8+n1+sh*math.sin(t*60),-14.6+1.3*E3(q/2.2),-9.9+n2+sh*math.cos(t*53)),(.0,-3.2,-10.75),50,2)
    elif P=='L6': camara(s,(.7+n1,-6.6,-2.6),(0,.4,1.6),42,4)
    elif P=='fin': camara(s,(.8+n1,-13.3,-9.7+n2),(.0,-3.2,-10.6),50,0)
    return P
def frame(t,out): estado(t); s.render.filepath=out; bpy.ops.render.render(write_still=True); [a.limpia() for a in(H,L,N)]
if __name__=='__main__':
    if sys.argv[1]=='fotos':
        monta(270,480,5,.15); ts=[float(x) for x in sys.argv[2:]] or [round(a+(b-a)*k,2) for (n,a),(m,b) in zip(CORTE(),CORTE()[1:]+[('z',T)]) for k in(.25,.8)]
        for i,x in enumerate(ts): frame(x,f'/tmp/act/f/p{i:02d}.jpg')
        import cv2; I=[cv2.imread(f'/tmp/act/f/p{i:02d}.jpg') for i in range(len(ts))]; I+=[I[0]*0]*(-len(I)%10); cv2.imwrite('/tmp/d.jpg',np.vstack([np.hstack(I[i:i+10]) for i in range(0,len(I),10)])); print(ts)
    else:
        monta(720,1280,6,.1); d=sys.argv[2]; os.makedirs(d,exist_ok=True); a,b,st=[int(x) for x in sys.argv[3:6]]
        for i in range(a,min(b,int(T*FPS)),st):
            o=f'{d}/{i:04d}.jpg'
            if not os.path.exists(o): frame(i/FPS,o)
        print('FIN')
