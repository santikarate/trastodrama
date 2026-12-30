# personajes de "El mando": mando y peseta.  python3 mandoc.py trabajo... [-d]
import sys; ARGS=sys.argv[1:]; EXTRA='extra' in ARGS; EXTRA2='salon' in ARGS; AG='aguacate' in ARGS; ARGS=[a for a in ARGS if a not in('extra','salon','aguacate')]
_s=open('/tmp/td/motor/personajes/solts.py').read().split("HD={")[0].replace("JOBS=sys.argv[1:]","JOBS=ARGS")
exec(_s)
def mando():
    f=dict(cx=0,ez=.62,ex=.30,re=.265,mz=.02,mw=.26,lip=.028,iris=(.10,.42,.30),bw=.052)
    def pinta(v,c):
        k=front(v,-.60,.60,-1.52,1.28,.03); return c*(1-k)+np.array([.070,.078,.105])*k
    F=cuerpo(sbox(.80,.34,-1.72,1.46,3.6,8),f,(.030,.034,.05),(.045,.05,.075),360,340,.32,coat=.6,sss=.02,bl=(.75,.18,.22),blq=.45,pinta=pinta,lid=(.05,.055,.085),l2=(.085,.092,.125),lip=(.55,.13,.15),brow=(.62,.63,.70))
    ell((0,F.y(0,.30)-.02,.30),(.075,.075,.06),F.mskin2)
    cols=[(.85,.06,.05),(.10,.55,.18),(.95,.68,.05),(.08,.28,.80)]
    for i,c in enumerate(cols): x=-.42+i*.28; ell((x,F.y(x,-.46)-.005,-.46),(.10,.05,.062),mat('bc%d'%i,c,.25,coat=.8),n=30)
    g=mat('gb',(.62,.65,.72),.4,coat=.3); dk=mat('dk3',(.03,.035,.05),.5); n=0
    for r in range(4):
        for c in range(3):
            x=(c-1)*.36; z=-.70-r*.215; y=F.y(x,z); ell((x,y-.005,z),(.125,.055,.075),g,n=30); txt(['1','2','3','4','5','6','7','8','9','-','0','+'][n],(x,y-.068,z),.115,dk); n+=1
    r=mat('pw',(.9,.04,.04),.2,coat=1,emit=.4); ell((-.42,F.y(-.42,1.20)-.0,1.20),(.085,.05,.085),r,n=30)
    ell((.0,-.02,1.46),(.14,.12,.07),mat('ir',(.35,.01,.03),.08,coat=1),n=30); return F
def peseta():
    f=dict(cx=0,ez=.22,ex=.31,re=.25,mz=-.36,mw=.29,lip=.032,iris=(.35,.20,.06),lash=1,bw=.04)
    R=1.12
    def fn(p,t):   # disco de canto redondeado, eje Y
        q=2*t-1; r=R*max(0,1-abs(q)**7)**(1/7)*(1 if 0<t<1 else 0); return np.c_[r*np.cos(p),np.full_like(p,.17*q),r*np.sin(p)]
    # malla con caras delanteras densas
    nr,nu=150,260; V=[];Fc=[]
    prof=[(R*.90*i/nr,-.15) for i in range(1,nr+1)]+[(R*.93,-.165),(R*.95,-.20),(R*.985,-.21),(R,-.18),(R,0),(R,.18),(R*.985,.21),(R*.95,.2),(R*.5,.17)]
    V.append((0,-.15,0)); a=np.linspace(0,2*np.pi,nu,endpoint=False)
    for r,y in prof: V+= [(r*math.cos(q),y-.10*max(0,1-(r/(R*.9))**2),r*math.sin(q)) if y==-.15 else (r*math.cos(q),y,r*math.sin(q)) for q in a]
    V[0]=(0,-.25,0); V.append((0,.17,0)); L_=len(V)-1
    for j in range(nu): Fc.append((0,1+j,1+(j+1)%nu)); 
    for i in range(len(prof)-1):
        for j in range(nu): p,q=1+i*nu+j,1+i*nu+(j+1)%nu; Fc.append((p,p+nu,q+nu,q))
    b0=1+(len(prof)-1)*nu
    for j in range(nu): Fc.append((b0+j,L_,b0+(j+1)%nu))
    v=np.array(V); d=np.hypot(v[:,0],v[:,2]); col=np.tile(np.array([.86,.52,.13]),(len(v),1)); rng=np.random.default_rng(3)
    n=np.sin(v[:,0]*7+1)*np.sin(v[:,2]*6+2); k=(np.clip((d-.72)/.35,0,1)*(.45+.35*n))[:,None]; col=col*(1-k)+np.array([.36,.20,.05])*k
    blushcol(col,v,f,0,(.95,.28,.12),.55)
    m=mat('pt',(1,1,1),.34,attr='col',metal=.55,coat=.4); b=mesh('body',v,Fc,m,cols=col); F=Face(b,f)
    sk=mat('l2',(.80,.47,.12),.35,metal=.4); commons(F,sk,sk,mat('lid',(.62,.30,.06),.35,metal=.3),mat('lip',(.62,.04,.05),.25,coat=.8),(.20,.09,.02))
    ell((0,F.y(0,-.08)-.02,-.08),(.075,.075,.065),sk)
    # leyenda en arco
    dk=mat('le',(.40,.21,.05),.4,metal=.5); t='UNA PESETA'
    for i,c in enumerate(t):
        q=math.radians(150-i*120/(len(t)-1)); r=.93; x,z=r*math.cos(q),r*math.sin(q); txt(c,(x,F.y(x,z)-.012,z),.215,dk,rot=(90,-(math.degrees(q)-90),0))
    for i in range(26):
        q=math.radians(200+i*140/25); r=.95; x,z=r*math.cos(q),r*math.sin(q); ell((x,F.y(x,z)-.005,z),(.022,.02,.022),dk,n=12)
    return F
def mando_v():
    F=mando(); rg=np.random.default_rng(2); ms_=[mat('ba%d'%i,(c,c,c*1.02),.8,sheen=.4) for i,c in enumerate((.80,.88,.72))]
    for i in range(170):   # barba
        q=rg.uniform(-1,1); x=.50*q; z=-.20-.05*rg.uniform(0,1)+.22*abs(q)**2.2; L_=(.62-.30*q*q)*rg.uniform(.75,1.1); y=F.y(x,z)-.03-rg.uniform(0,.10)
        tube([(x,y,z),(x*1.05+.03*math.sin(i),y-.07,z-L_*.5),(x*.72+.04*math.sin(i*2.),y-.05,z-L_)],[.045,.045,.008],ms_[i%3],n=8,sub=4)
    for sd in(-1,1):
        for k in range(9): z=.165-.012*k; tube([(sd*.02,F.y(0,z)-.05,z),(sd*.18,F.y(sd*.18,z)-.07-.005*k,z+.01),(sd*(.36+.012*k),F.y(sd*.36,z)-.05,z-.10-.01*k)],[.03,.034,.006],ms_[k%3],n=8,sub=4)
    return F
def lz(n): return globals()[n]()
HD={'tele':(lambda:lz('tele'),e(lid=42,brow=(.03,.03,.06),roll=0),ms(.24)),'mando_s':(mando,e(lid=80,low=66,brow=(.10,-.02,.13),pupil=.6),ms(-.10)),'mando_d':(mando,e(lid=12,brow=(-.02,-.02,-.04),roll=0),ms(-.02)),'mando_v':(mando_v,e(lid=30,brow=(.02,.02,.03),roll=6),ms(.10)),'mando':(mando,e(lid=54,brow=(.10,-.06,.02),roll=8,pupil=.85),ms(-.04)),
 'mando_f':(mando,e(lid=34,brow=(-.03,.06,.0),roll=-6),ms(.20)),
 'peseta':(peseta,e(lid=40,brow=(.02,.03,.06),roll=2),ms(.22))}
OUT='/tmp/dv/' if draft else '/tmp/rv/'
def brazos(n,c,r,ro,mt=0):
    for part in('upper','fore'):
        s=reset(); s.cycles.samples=20; s.render.resolution_percentage=70; m=mat('arm',c,ro,coat=.4,metal=mt); off=lambda z:z+1.45
        if part=='upper': tube([(0,0,off(0)),(0,0,off(-.27)),(0,0,off(-.54))],r,m,n=24)
        else: tube([(0,0,off(0)),(0,0,off(-.25)),(0,0,off(-.5))],r,m,n=24); hand((0,-.02,off(-.58)),(0,0,-1),m,s=1.12)
        render(s,f'{OUT}{n}_{part}.png',(.3,.7,0,1))
def sofa():
    os.environ['BG']='x'; exec(open('/home/claude/s/bg2.py').read().split("if which=='cellar':")[0],globals())
    rg=np.random.default_rng(6); te=mat('te',(.50,.13,.10),.95,sheen=.35,bump=.9); t2=mat('t2',(.42,.10,.085),.95,sheen=.35,bump=.9); hi=mat('hi',(.80,.42,.22),.8)
    def cojin(x0,x1,z0,z1,y,b,m,n=90):   # panel mullido
        X=np.linspace(0,1,n); v=[(x0+(x1-x0)*i,y-b*(max(0,(1-abs(2*i-1)**4)*(1-abs(2*j-1)**4)))**.6-.05*math.sin(i*17+j*5)*math.sin(j*9),z0+(z1-z0)*j) for j in X for i in X]
        f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; return mesh('c',v,f,m)
    cojin(-5.2,-.05,-1.7,3.6,6.4,.95,te); cojin(.05,5.2,-1.7,3.6,6.4,.95,te)
    tube([(0,6.25,-1.7),(0,6.2,1),(0,6.25,3.6)],.06,hi); tube([(x,5.95+.25*abs(math.sin(x*.6)),3.55+.05*math.sin(x*3)) for x in np.linspace(-5,5,60)],.08,hi,sub=1)
    # cojin de arriba, hundido, con rendija de luz
    v,f=lathe(sbox(5.6,2.4,3.75,6.6,6,5),120,60); o=mesh('ar',v,f,t2); o.location=(0,4.0,.0); tube([(x,1.75,3.95) for x in np.linspace(-5,5,40)],.07,hi,sub=1)
    box3((0,6.9,3.68),(11,.1,.5),mat('luz',(1,.80,.45),emit=9),.01)
    n=80; v=[(-6+12*i/(n-1),-3+10*j/(n-1),-1.62+.10*math.sin(i*.35)*math.sin(j*.3)) for j in range(n) for i in range(n)]; mesh('su',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],t2)
    cr=mat('cr',(.85,.58,.28),.9); 
    for i in range(70): r=rg.uniform(.03,.09); ell((rg.uniform(-4,4),rg.uniform(1.5,5),-1.55),(r,r*.8,r*.7),cr,n=10)
    pw=mat('pw',(.97,.93,.80),.8,sss=.2); py=mat('py',(.95,.66,.15),.6)
    for x,y in((-2.6,4.2),(1.6,4.7),(3.1,3.9)):
        for k in range(9): ell((x+rg.normal(0,.16),y+rg.normal(0,.12),-1.30+rg.normal(0,.12)),(rg.uniform(.12,.2),)*3,pw,n=20)
        ell((x,y-.25,-1.36),(.09,.09,.09),py,n=14)
    bl=mat('bo',(.08,.30,.72),.3,coat=.6); tube([(-1.7,4.9,-1.4),(-.3,5.3,-1.2)],.10,bl,sub=1); tube([(-1.95,4.83,-1.44),(-1.7,4.9,-1.4)],[.02,.09],mat('pu',(.8,.8,.8),.2,metal=1),sub=1)
    so=mat('so',(.20,.52,.42),.95,sheen=.4,bump=.6); tube([(2.3,5.2,-.4),(2.35,5.0,-1.0),(2.9,4.7,-1.25),(3.4,4.6,-1.2)],[.30,.32,.34,.26],so,n=30); tube([(2.3,5.2,-.42),(2.29,5.22,-.25)],.34,mat('s2',(.95,.88,.72),.95),n=30,sub=1)
    bt=mat('bt',(.92,.75,.20),.25,coat=.7); ell((-3.4,4.3,-1.35),(.32,.12,.32),bt,rot=(D(25),0,D(20)))
    for a in range(4): ell((-3.4+.09*(1 if a%2 else -1),4.15,-1.33+.09*(1 if a<2 else -1)),(.035,.04,.035),mat('h',(.1,.05,.02),.8),n=10)
    pe=mat('pe',(.05,.05,.06),.5)
    for x in(-.9,.6,2.0,-2.1): ell((x,2.9+rg.uniform(0,.8),-1.52),(.16,.09,.05),pe,rot=(0,0,rg.uniform(0,3)),n=16)
    L((0,5.6,3.4),4,520,(1,.70,.38),(0,3,-1.5)); L((-3,-6,3),4,330,(1,.72,.55),(0,4,0)); L((4,-3,1),3,160,(.55,.50,1),(0,4,0)); s=bpy.context.scene
    s.world.node_tree.nodes['Background'].inputs[0].default_value=(.55,.35,.5,1); s.world.node_tree.nodes['Background'].inputs[1].default_value=.35; s.cycles.samples=24; s.render.resolution_percentage=60; render(s,'/tmp/rv/sofa.png')
def tele():
    f=dict(cx=0,ez=.30,ex=.42,re=.27,mz=-.34,mw=.32,lip=.035,iris=(.05,.55,.75),lash=1,bw=.045)
    def pinta(v,c): k=front(v,-1.54,1.54,-.86,.98); g=np.clip((v[:,2]+.9)/1.9,0,1)[:,None]; return c*(1-k)+(np.array([.03,.10,.42])*(1-g)+np.array([.06,.50,.72])*g)*k
    F=cuerpo(sbox(1.68,.20,-1.0,1.12,8,14),f,(.03,.03,.04),(.03,.03,.04),460,360,.14,coat=1,bl=(.95,.3,.6),pinta=pinta,lid=(.05,.32,.62),l2=(.08,.42,.68),lip=(.85,.10,.25),brow=(.02,.05,.16))
    mt=mat('mt',(.60,.62,.66),.2,metal=1); tube([(0,0,-.95),(0,0,-1.35)],.14,mt,sub=1); v,ff=lathe(lambda p,t:np.c_[.85*np.cos(p)*(0<t<1),.42*np.sin(p)*(0<t<1),np.full_like(p,-1.44+.12*t)],90,16); mesh('pie',v,ff,mt)
    ell((0,F.y(0,-.02)-.02,-.02),(.065,.065,.055),F.mskin2); ell((1.35,F.y(1.35,-.93)-.01,-.93),(.03,.02,.03),mat('led',(.2,1,.4),emit=5),n=12); return F
def salon():
    os.environ['BG']='x'; exec(open('/home/claude/s/bg2.py').read().split("if which=='cellar':")[0],globals())
    shell((.20,.42,.44),(.42,.24,.12)); wh=mat('zo',(.88,.84,.76),.5); box3((0,6.2,-1.35),(14,.12,.5),wh,.02)
    for i in range(12): box3((-5.5+i,6.28,2.5),(.42,.02,8),mat('ra',(.23,.46,.48),.8),.001)
    te=mat('te',(.62,.16,.12),.95,sheen=.35,bump=.5)
    box3((-1.9,5.2,-.7),(4.6,1.6,1.0),te,.25); box3((-1.9,5.8,.25),(4.6,.6,1.6),te,.28)
    for x in(-4.2,.4): box3((x,5.1,-.35),(.6,1.7,1.4),te,.25)
    for x,c in((-3.0,(.92,.66,.18)),(-.8,(.16,.42,.50))): o=box3((x,4.9,.25),(.95,.35,.95),mat('cj%d'%int(x*10),c,.9,sheen=.3),.2); o.rotation_euler=(D(-12),D(12 if x<-1 else -9),0)
    wd=mat('w',(.36,.18,.08),.5,coat=.2)
    for x,z,w,h,c in((-3.1,3.1,1.3,1.6,(.90,.72,.45)),(-1.4,3.4,1.1,1.1,(.80,.42,.35)),(.2,3.0,1.0,1.4,(.45,.62,.48))): box3((x,6.2,z),(w+.18,.1,h+.18),wd,.02); box3((x,6.13,z),(w,.04,h),mat('cu%d'%int(x*10),c,.8),.01); ell((x,6.1,z-.1),(w*.25,.03,h*.25),mat('cv%d'%int(x*10),(.95,.88,.78),.8))
    cyl(2.2,5.4,-1.6,2.2,.05,mat('la',(.75,.6,.35),.25,metal=1)); cyl(2.2,5.4,-1.6,-1.5,.45,wd); cyl(2.2,5.4,2.0,2.9,.75,mat('pa',(1,.82,.52),.8,emit=1.3),.45)
    cyl(3.7,5.0,-1.6,-.6,.45,mat('ma',(.85,.48,.28),.6),.55); g=mat('ho',(.12,.40,.16),.5)
    for i in range(16): a=i*2.4; leaf((3.7,5.0,-.6),(math.cos(a),-.2+.5*math.sin(a),1.6+.4*(i%3)),1.7,.2,g,droop=.35)
    L((-3,-3,6),4,900,(1,.86,.66),(0,5,0)); L((2.2,4.6,2.6),1,160,(1,.70,.38),(2,5,-1)); L((4,-5,3),4,300,(.80,.88,1),(0,5,0)); s=bpy.context.scene
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.45; s.cycles.samples=22; s.render.resolution_percentage=58; render(s,'/tmp/rv/salon.png')
for k in JOBS:
    s=reset(); s.cycles.samples=12 if draft else 18; s.render.resolution_percentage=28 if draft else 70
    mk,E,Ms=HD[k]; F=mk(); f=F.f
    bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
    Q=[('X',E,Ms['X'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be),('gL',dict(E,gaze=(-.8,0)),Ms['X'],be)]
    for q,EE,M,b in Q: F.parts(EE,M); render(s,f'{OUT}{k}_{q}.png',b); F.clear()
    json.dump(dict(bm=bm,be=be),open(f'{OUT}{k}.json','w'))

if 'x' in sys.argv and __name__=='__main__':
    pass
if EXTRA: brazos('mando',(.07,.078,.105),.058,.35); brazos('peseta',(.80,.46,.12),.055,.35,.45); sofa()

if EXTRA2: salon()
if 'aguacate' in sys.argv[1:] or AG:
    s=reset(); s.cycles.samples=20; s.render.resolution_percentage=60
    def fn(p,t): z=-1.05+2.1*t; q=2*t-1; r=(.80-.24*(q+.15))*max(0,1-abs(q)**2.6)**.5; return np.c_[r*np.cos(p),r*np.sin(p),np.full_like(p,z)]
    v,f=lathe(fn,200,160); mesh('a',v,f,mat('ag',(.055,.13,.035),.38,coat=.5,bump=.9)); ell((0,0,1.04),(.10,.10,.09),mat('ra',(.32,.18,.07),.8)); render(s,'/tmp/rv/aguacate_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open('/tmp/rv/aguacate.json','w'))
