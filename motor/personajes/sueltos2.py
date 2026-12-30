# Personajes de los sueltos "La de la vergüenza", "El táper que no volvió" y "Voy a mirar otra vez"
import sys; A2=[a for a in sys.argv[1:] if a!='-d']; DR='-d' in sys.argv
sys.argv=['x','extra_no']+(['-d'] if DR else [])
_t=open('/tmp/trastodrama/motor/personajes/mandoc.py').read().split("for k in JOBS:\n")[0]; exec(_t)
def grano(F,n,sx,z0,z1,cols,seed=1,evita=True,xm=-9):
    rg=np.random.default_rng(seed); ms_=[mat('gr%d'%i,c,.85) for i,c in enumerate(cols)]; f=F.f
    for i in range(n):
        x=rg.uniform(-sx,sx); z=rg.uniform(z0,z1)
        if x<xm or (abs(x)/1.32)**2.35+(abs(z+.05)/.97)**2.6>.90: continue
        if evita and ((abs(abs(x)-f['ex'])<f['re']*1.45 and abs(z-f['ez'])<f['re']*1.7) or (abs(x)<f['mw']*1.7 and abs(z-f['mz'])<.24)): continue
        try: y=F.y(x,z)
        except Exception: continue
        r=rg.uniform(.022,.05); ell((x,y-.008,z),(r*1.3,r*.7,r),ms_[i%len(ms_)],rot=(0,rg.uniform(0,3),0),n=10)
def ruido(v,c,k=.10):
    n=np.sin(v[:,0]*11+1)*np.sin(v[:,2]*13+2)+.6*np.sin(v[:,0]*23+v[:,2]*19); return np.clip(c*(1+k*n[:,None]),0,1)
CR=[(.92,.55,.18),(.72,.34,.08),(.98,.70,.30),(.60,.26,.06)]
def croqueta():
    f=dict(cx=0,ez=.16,ex=.36,re=.28,mz=-.40,mw=.29,lip=.03,iris=(.32,.16,.05),lash=1,bw=.05)
    F=cuerpo(sbox(1.32,.80,-1.02,.92,2.35,2.6),f,(.66,.29,.07),(.86,.46,.13),380,300,.7,coat=.05,sss=.1,bl=(.95,.30,.15),pinta=ruido,lid=(.62,.27,.07),l2=(.78,.40,.12),lip=(.70,.05,.07),brow=(.22,.09,.02))
    grano(F,420,1.2,-.9,.85,CR); return F
def croqueta_m():
    f=dict(cx=.10,ez=.16,ex=.31,re=.26,mz=-.40,mw=.24,lip=.028,iris=(.32,.16,.05),lash=1,bw=.05); rg=np.random.default_rng(5)
    base=sbox(1.32,.80,-1.02,.92,2.35,2.6)
    def fn(p,t): q=base(p,t).copy(); q[:,0]=np.maximum(q[:,0],-.62+.05*np.sin(q[:,2]*9))+.0; return q
    def pinta(v,c):
        c=ruido(v,c); k=np.clip((-.50+.05*np.sin(v[:,2]*8)-v[:,0])/.03,0,1)[:,None]; return c*(1-k)+np.array([.96,.86,.66])*k
    F=cuerpo(fn,f,(.66,.29,.07),(.86,.46,.13),380,300,.7,coat=.05,sss=.1,bl=(.95,.30,.15),pinta=pinta,lid=(.62,.27,.07),l2=(.78,.40,.12),lip=(.70,.05,.07),brow=(.22,.09,.02))
    grano(F,380,1.2,-.9,.85,CR,xm=-.44); cm=mat('bch',(.97,.88,.70),.5,sss=.3); jm=mat('jam',(.80,.22,.20),.5)
    for i in range(16): z=rg.uniform(-.7,.62); ell((-.60+rg.uniform(-.05,.03),F.y(-.45,z)+.10+rg.uniform(0,.25),z),(rg.uniform(.07,.14),.12,rg.uniform(.07,.13)),cm,n=18)
    for i in range(6): z=rg.uniform(-.6,.5); ell((-.66,F.y(-.45,z)+.05,z),(.05,.05,.04),jm,n=12)
    return F
def aceituna():
    f=dict(cx=0,ez=.12,ex=.30,re=.25,mz=-.40,mw=.22,lip=.026,iris=(.30,.20,.05),bw=.05)
    F=cuerpo(sbox(.92,.88,-1.10,1.0,2.0,2.1),f,(.24,.30,.04),(.42,.50,.09),320,280,.18,coat=1,sss=.15,bl=(.80,.35,.12),blq=.35,lid=(.24,.30,.05),l2=(.38,.46,.09),lip=(.50,.14,.08),brow=(.08,.10,.01))
    rj=mat('pim',(.85,.06,.03),.2,coat=1); ell((0,-.10,.98),(.24,.24,.16),rj); ell((0,-.12,.93),(.32,.32,.08),mat('ao',(.20,.25,.04),.4)); ell((0,F.y(0,-.14)-.02,-.14),(.06,.06,.055),F.mskin2); return F
def taper():
    f=dict(cx=0,ez=.10,ex=.36,re=.28,mz=-.44,mw=.27,lip=.028,iris=(.07,.35,.55),bw=.055)
    def pinta(v,c):
        z=v[:,2]; k=np.clip((-.66+.05*np.sin(v[:,0]*4)-z)/.03,0,1)[:,None]*.75; return c*(1-k)+np.array([.86,.42,.14])*k   # mancha de tomate que no sale
    F=cuerpo(sbox(1.18,.72,-1.18,.80,6,9),f,(.62,.80,.88),(.74,.88,.94),380,300,.12,coat=1,sss=.25,bl=(.95,.40,.40),pinta=pinta,lid=(.42,.62,.74),l2=(.64,.80,.88),lip=(.62,.20,.22),brow=(.10,.18,.26))
    bo=mat('bor',(.55,.74,.84),.12,coat=1); tube([(-1.22,-.70,.80),(1.22,-.70,.80)],.075,bo,sub=1); tube([(-1.22,.70,.80),(1.22,.70,.80)],.075,bo,sub=1)
    for s_ in(-1,1): tube([(s_*1.22,-.70,.80),(s_*1.22,.70,.80)],.075,bo,sub=1)
    et=mat('et',(.96,.93,.82),.7); y=F.y(0,-.92); box3((.0,y-.012,-.94),(1.15,.02,.24),et,.01); txt('LENTEJAS',(0,y-.03,-.94),.19,mat('tin',(.08,.12,.45),.6)); ell((0,F.y(0,-.18)-.02,-.18),(.075,.07,.06),F.mskin2); return F
def tapa():
    f=dict(cx=0,ez=.22,ex=.36,re=.28,mz=-.40,mw=.28,lip=.034,iris=(.10,.30,.60),lash=1,bw=.042)
    def pinta(v,c): k=front(v,-.98,.98,-.86,.98,.03); return c*(1-k*.55)+np.array([.20,.52,.86])*k*.55
    F=cuerpo(sbox(1.24,.22,-1.12,1.24,7,8),f,(.03,.16,.50),(.06,.30,.70),400,340,.22,coat=.8,bl=(.95,.30,.45),pinta=pinta,lid=(.04,.18,.52),l2=(.10,.36,.74),lip=(.80,.05,.12),brow=(.02,.05,.20))
    c=mat('cl',(.03,.14,.44),.25,coat=.8)
    for s_ in(-1,1): box3((s_*1.30,-.02,.05),(.20,.22,.75),c,.05)
    box3((0,-.02,1.30),(.75,.22,.18),c,.05); ell((0,F.y(0,-.09)-.02,-.09),(.07,.07,.06),F.mskin2); return F
def tapa_r():
    f=dict(cx=0,ez=.10,ex=.30,re=.20,mz=-.20,mw=.17,lip=.028,iris=(.10,.45,.20),lash=1,bw=.03)
    F=cuerpo(sbox(.98,.62,-.46,.42,6,4),f,(.72,.03,.05),(.92,.08,.10),360,260,.2,coat=1,bl=(1,.35,.45),lid=(.60,.03,.10),l2=(.88,.10,.12),lip=(.98,.42,.55),brow=(.25,.01,.02)); return F
def film():
    f=dict(cx=0,ez=.34,ex=.31,re=.26,mz=-.20,mw=.25,lip=.028,iris=(.35,.28,.10),bw=.055)
    def pinta(v,c): k=(.5+.5*np.sin(v[:,2]*26+np.sin(v[:,0]*3)*2))[:,None]*.16; return np.clip(c*(1-k)+np.array([.95,.99,1.])*k,0,1)
    F=cuerpo(sbox(.80,.78,-1.38,1.26,2.0,12),f,(.60,.76,.84),(.74,.88,.93),340,320,.05,coat=1,sss=.2,bl=(.92,.45,.45),pinta=pinta,lid=(.46,.62,.70),l2=(.68,.82,.88),lip=(.66,.24,.24),brow=(.05,.04,.04))
    ct=mat('ct',(.62,.40,.20),.8); 
    for a,b in((1.22,1.52),(-1.60,-1.34)): tube([(0,0,a),(0,0,b)],.40,ct,sub=1,n=40)
    gl=mat('fi',(.85,.95,1),.03,coat=1,alpha=.32); n=30; V=[(.55+1.05*i/(n-1),-.62-.10*math.sin(i*.55+j*.3),1.15-2.35*j/(n-1)+.10*math.sin(i*.5)) for j in range(n) for i in range(n)]; mesh('sh',V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gl)
    bg=mat('big',(.05,.04,.04),.6)
    for s_ in(-1,1): tube([(s_*.03,F.y(0,-.05)-.05,-.045),(s_*.17,F.y(.17,-.06)-.05,-.06),(s_*.30,F.y(.30,-.0)-.04,.0)],[.035,.04,.008],bg,n=10)
    ell((0,F.y(0,.05)-.02,.05),(.07,.07,.06),F.mskin2); return F
def pizza():
    f=dict(cx=0,ez=.52,ex=.33,re=.27,mz=-.10,mw=.26,lip=.03,iris=(.12,.40,.12),lash=1,bw=.045); b0=sbox(1.20,.20,-1.50,1.15,7,10)
    def fn(p,t): q=b0(p,t).copy(); k=np.clip((q[:,2]+1.50)/2.45,0,1); q[:,0]*=.10+.90*k; return q
    F=cuerpo(fn,f,(.95,.56,.10),(.97,.68,.20),400,360,.35,coat=.5,sss=.15,bl=(.95,.25,.10),pinta=lambda v,c:ruido(v,c,.07),lid=(.80,.40,.06),l2=(.93,.60,.16),lip=(.78,.05,.05),brow=(.28,.10,.02))
    cr=mat('cor',(.72,.38,.12),.75,bump=.4); tube([(-1.24,-.02,1.12),(-.6,-.08,1.24),(0,-.10,1.28),(.6,-.08,1.24),(1.24,-.02,1.12)],[.20,.24,.25,.24,.20],cr,n=26)
    pp=mat('pep',(.62,.05,.03),.4,coat=.6); pd=mat('pe2',(.45,.03,.02),.5); al=mat('alb',(.10,.38,.08),.5)
    for x,z,r in((-.72,.12,.17),(.70,.20,.18),(.12,-.62,.19),(-.10,-1.02,.13)): y=F.y(x,z); ell((x,y-.01,z),(r,.05,r),pd,n=30); ell((x,y-.03,z),(r*.86,.05,r*.86),pp,n=30)
    for x,z,a in((.36,-.36,.5),(-.32,-.50,-.6)): ell((x,F.y(x,z)-.03,z),(.13,.03,.06),al,rot=(0,a,0),n=16)
    ch=mat('que',(.98,.74,.26),.3,coat=.6); tube([(.02,-.10,-1.42),(.03,-.12,-1.62),(.02,-.12,-1.74)],[.08,.05,.06],ch,n=14); return F
def plato():
    w=mat('pl',(.94,.94,.96),.12,coat=1); z=mat('pz',(.06,.20,.62),.15,coat=1); ell((0,0,-.02),(2.1,.8,.17),w,n=60); ell((0,-.12,.0),(1.95,.8,.12),z,n=60); ell((0,-.20,.03),(1.80,.8,.11),w,n=60)
def armario():
    os.environ['BG']='x'; exec(open('/home/claude/s/bg2.py').read().split("if which=='cellar':")[0],globals())
    wd=mat('mw',(.46,.25,.11),.55,coat=.15,bump=.2); w2=mat('m2',(.58,.34,.16),.5,coat=.2); rg=np.random.default_rng(3)
    box3((0,6.4,2),(12,.2,14),wd)
    for x in(-4.3,4.3): box3((x,2,2),(.35,10,14),w2)
    for z in(-1.75,2.35): box3((0,2.9,z),(8.6,7,.22),w2,.03)
    C=[(.10,.42,.75),(.90,.30,.22),(.20,.62,.42),(.95,.70,.15),(.62,.35,.70)]; tr=mat('tr',(.72,.86,.92),.12,coat=1)
    def tp(x,y,z,w,h,c): box3((x,y,z+h/2),(w,1.1,h),tr,.10); box3((x,y,z+h+.05),(w+.14,1.2,.14),mat('t%d'%int(x*100+z*37),C[c],.25,coat=.8),.05)
    for x,l in((-2.9,[(1.7,.7,0),(1.4,.55,1),(1.5,.5,2)]),(-.9,[(1.5,.55,3),(1.5,.55,4)]),(2.9,[(1.7,.9,2),(1.3,.6,3),(1.1,.4,0)]),(1.1,[(1.3,.5,1)])):
        z=-1.62
        for w,h,c in l: tp(x+rg.uniform(-.1,.1),4.9,z,w,h,c); z+=h+.13
    for x,l in((-2.6,[(1.9,.8,1),(1.5,.5,3)]),(.2,[(1.6,.7,0),(1.3,.5,2)]),(2.7,[(1.5,1.0,4)])):
        z=2.48
        for w,h,c in l: tp(x,4.9,z,w,h,c); z+=h+.13
    for i in range(5): o=box3((.35+i*.17,5.4,-1.05),(.09,1.2,1.1),mat('lp%d'%i,C[i],.25,coat=.8),.03); o.rotation_euler=(0,D(12),0)
    L((0,-4,6),5,620,(1,.90,.74),(0,4,0)); L((-4,-3,1),3,200,(1,.75,.5),(0,5,0)); L((4,-4,2),3,180,(.75,.85,1),(0,5,0)); s=bpy.context.scene
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.4; s.cycles.samples=24; s.render.resolution_percentage=60; render(s,'/tmp/rv/armario.png')
HD={'croqueta':(croqueta,e(lid=42,brow=(.03,.02,.05),roll=4),ms(.20)),'croqueta_s':(croqueta,e(lid=80,low=66,brow=(.10,-.02,.13),pupil=.6),ms(-.12)),
 'croqueta_m':(croqueta_m,e(lid=70,low=62,brow=(.12,-.04,.08),pupil=.75),ms(-.08)),'aceituna':(aceituna,e(lid=26,brow=(.0,.02,.0)),ms(-.03)),
 'taper':(taper,e(lid=56,brow=(.12,-.07,.03),roll=8,pupil=.9),ms(.02)),'taper_s':(taper,e(lid=80,low=66,brow=(.10,-.02,.13),pupil=.6),ms(-.12)),
 'tapaz':(tapa,e(lid=36,brow=(-.07,.07,.0),roll=-8),ms(-.10)),'tapa_n':(tapa,e(lid=64,brow=(.06,-.02,.08)),ms(-.02)),'tapa_r':(tapa_r,e(lid=50,brow=(.02,.02,.05)),ms(.28)),
 'film':(film,e(lid=30,brow=(.02,.04,.03),roll=-3),ms(.20)),'pizza':(pizza,e(lid=44,brow=(.03,.03,.06),roll=2),ms(.32))}
for k in A2:
    if k in('armario','plato'):
        if k=='armario': armario()
        else: s=reset(); s.cycles.samples=20; s.render.resolution_percentage=70; plato(); render(s,OUT+'plato_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT+'plato.json','w'))
        continue
    if k.startswith('br_'): brazos(k[3:],*dict(croqueta=((.80,.42,.12),.062,.6),taper=((.60,.78,.87),.062,.15))[k[3:]]); continue
    s=reset(); s.cycles.samples=12 if draft else 18; s.render.resolution_percentage=28 if draft else 70
    mk,E,Ms=HD[k]; F=mk(); f=F.f
    bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
    Q=[('X',E,Ms['X'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be),('gL',dict(E,gaze=(-.8,0)),Ms['X'],be)]
    for q,EE,M,b in Q: F.parts(EE,M); render(s,f'{OUT}{k}_{q}.png',b); F.clear()
    json.dump(dict(bm=bm,be=be),open(f'{OUT}{k}.json','w'))
