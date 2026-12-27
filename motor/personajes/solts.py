# Vídeos sueltos "El yogur", "El cargador" y "La vela": python3 solts.py trabajo... [-d borrador]
import sys; JOBS=sys.argv[1:]
sys.argv=['x']; src=open('/tmp/td/motor/personajes/vela.py').read().split("S=ms(.12)")[0].replace('''sys.argv[1:]''','[]')
exec(src); draft='-d' in JOBS; JOBS=[x for x in JOBS if x!='-d']; OUT='/tmp/dv/' if draft else '/tmp/rv/'
c3=open('/home/claude/s/chars3.py').read().split("S3={")[0].replace("'2%'","'1%'").replace("'MAÑANA'","'HOY'").replace("(0,y-.0,-1.12),.19","(0,y-.0,-1.13),.25")
c3="def phone(pose):"+c3.split("def phone(pose):")[1]; exec(c3)
def arms(*a,**k): pass
_b3='def box3'+open('/home/claude/v/bg.py').read().split('def box3')[1].split('def archpts')[0]; exec(_b3)
def cuerpo(fn,f,c0,c1,nu=300,nv=260,rough=.3,bl=(.95,.35,.35),blq=.5,coat=.4,sss=.15,l2=None,lid=None,lip=(.65,.16,.18),brow=(.05,.03,.03),pinta=None):
    v,fc=lathe(fn,nu,nv); z=v[:,2]; g=np.clip((z-z.min())/np.ptp(z),0,1)[:,None]; col=np.array(c0)*(1-g)+np.array(c1)*g
    if pinta: col=pinta(v,col)
    blushcol(col,v,f,0,bl,blq); m=mat('cu',(1,1,1),rough,sss=sss,attr='col',coat=coat); b=mesh('body',v,fc,m,cols=col); F=Face(b,f); mid=np.array(c1)
    commons(F,m,mat('l2',tuple(l2 or mid*.9),.35,sss=.1),mat('lid',tuple(lid or mid*.75),.35,sss=.1),mat('lip',lip,.3,coat=.4),brow); return F
def leche():
    f=dict(cx=0,ez=.12,ex=.33,re=.25,mz=-.42,mw=.26,lip=.028,iris=(.08,.28,.55),bw=.05)
    def pinta(v,c): z=v[:,2]; k=np.clip((-.78+.07*np.sin(v[:,0]*5)-z)/.015,0,1)[:,None]; k2=np.clip((z-.62)/.015,0,1)[:,None]; k=np.maximum(k,k2); return c*(1-k)+np.array([.05,.25,.70])*k
    F=cuerpo(sbox(.82,.66,-1.5,.80,7,22),f,(.90,.90,.90),(.92,.92,.92),360,300,.35,pinta=pinta,lid=(.60,.68,.80),l2=(.80,.82,.86))
    az=mat('az',(.05,.25,.70),.35,coat=.4); bl=mat('bl',(.9,.9,.92),.35,coat=.4)
    V=[(-.80,-.64,.74),(.80,-.64,.74),(.80,.64,.74),(-.80,.64,.74),(-.80,-.02,1.32),(.80,-.02,1.32),(.80,.02,1.32),(-.80,.02,1.32)]
    o=mesh('t',V,[(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7),(4,5,6,7)],az,smooth=False); o.modifiers.new('b','BEVEL').width=.03; box3((0,0,1.42),(1.62,.09,.26),bl,.02)
    txt('LECHE',(0,F.y(0,-1.12)-.02,-1.12),.33,mat('w',(1,1,1),.5)); ell((0,F.y(0,-.12)-.02,-.12),(.07,.07,.06),F.mskin2); return F
def huevo():
    f=dict(cx=0,ez=.02,ex=.29,re=.25,mz=-.50,mw=.24,lip=.028,iris=(.30,.16,.05),bw=.05); rg=np.random.default_rng(4)
    def fn(p,t): q=2*t-1; r=.92*max(0,1-abs(q)**2.0)**.5*(1-.17*q); return np.c_[r*np.cos(p),r*.95*np.sin(p),np.full_like(p,-1.25+2.3*t)]
    def pinta(v,c):
        for i in range(60): p=v[rg.integers(len(v))]; d=np.linalg.norm(v-p,axis=1); k=(np.clip((rg.uniform(.012,.035)-d)/.01,0,1)*.6)[:,None]; c=c*(1-k)+np.array([.45,.20,.08])*k
        return c
    F=cuerpo(fn,f,(.80,.50,.32),(.90,.62,.43),300,260,.45,sss=.3,coat=.1,pinta=pinta); ell((0,F.y(0,-.20)-.02,-.20),(.07,.07,.06),F.mskin2); return F
def cargador():
    f=dict(cx=0,ez=.18,ex=.33,re=.27,mz=-.36,mw=.27,lip=.028,iris=(.08,.45,.25),bw=.055); F=cuerpo(sbox(.95,.70,-1.0,.95,4.5,7),f,(.78,.80,.84),(.92,.93,.95),340,280,.22,coat=.8,lid=(.55,.60,.70),l2=(.78,.80,.84))
    mt=mat('mt',(.80,.81,.84),.15,metal=1)
    for x in(-.36,.36): tube([(x,0,.85),(x,0,1.42)],[.10,.10],mt,sub=1); ell((x,0,1.42),(.10,.10,.08),mt)
    w=mat('ca',(.90,.91,.93),.4,coat=.2); tube([(0,0,-.95),(0,-.05,-1.25),(.25,-.15,-1.50),(.75,-.1,-1.52),(1.15,0,-1.35),(1.38,0,-1.02)],.075,w); tube([(0,0,-.95),(0,-.03,-1.15)],.13,w,sub=1); tube([(1.34,0,-1.08),(1.45,0,-.80)],.13,w,sub=1); tube([(1.45,0,-.80),(1.50,0,-.65)],.075,mt,sub=1); ell((0,F.y(0,-.08)-.02,-.08),(.07,.07,.06),F.mskin2); return F
def bateria():
    f=dict(cx=0,ez=.22,ex=.33,re=.27,mz=-.36,mw=.28,lip=.04,iris=(.30,.12,.55),lash=1,bw=.035); F=cuerpo(sbox(.88,.36,-1.35,1.15,3.2,6),f,(.75,.10,.42),(.95,.36,.62),340,300,.16,coat=1,bl=(1,.2,.4),lid=(.55,.12,.55),l2=(.90,.32,.58),lip=(.70,.01,.06),brow=(.16,.02,.10))
    for i in range(4): x=-.33+i*.22; ell((x,F.y(x,-.98)-.01,-.98),(.055,.03,.055),mat('le%d'%i,(.45,1,.65),emit=4),n=16)
    ell((0,F.y(0,-.06)-.02,-.06),(.065,.065,.055),F.mskin2); return F
def tablet():
    f=dict(cx=0,ez=.30,ex=.36,re=.29,mz=-.34,mw=.28,lip=.032,iris=(.05,.45,.40),lash=1,bw=.045)
    def pinta(v,c): k=front(v,-1.16,1.16,-1.36,1.30); g=np.clip((v[:,2]+1.3)/2.5,0,1)[:,None]; return c*(1-k)+(np.array([.85,.30,.12])*(1-g)+np.array([.95,.62,.20])*g)*k
    F=cuerpo(sbox(1.32,.20,-1.52,1.46,6,12),f,(.03,.03,.04),(.03,.03,.04),420,360,.12,coat=1,pinta=pinta,lid=(.75,.28,.10),l2=(.92,.52,.18),lip=(.55,.05,.05),brow=(.12,.03,.01)); return F
def mano():
    sk=mat('sk',(.80,.46,.32),.5,sss=.3,sr=(1,.35,.2)); un=mat('un',(.92,.62,.52),.25,sss=.2,coat=.5); mg=mat('mg',(.10,.22,.42),.9,sheen=.3,bump=.2)
    tube([(3.2,.1,-1.0),(2.2,.05,-1.0),(1.55,.0,-1.0)],[.62,.60,.56],mg,n=28); tube([(1.7,0,-1.0),(1.35,-.15,-1.0),(1.10,-.35,-1.0)],[.40,.42,.40],sk,n=28)
    for i in range(4):
        z=-.70-i*.215; L=(.02,-.12,-.05,.16)[i]; tube([(1.15,-.45,z*.6-.42),(1.02,-.95,z),(.55,-1.30,z),(L,-1.36,z)],[.17,.135,.125,.105],sk,n=20); ell((L+.02,-1.46,z),(.075,.03,.065),un,n=20)
def fusible():
    gl=mat('g',(.80,.90,.97),.05,coat=1,alpha=.35); mt=mat('mt',(.85,.62,.25),.18,metal=1)
    for a,b,r,m in((-.8,.8,.34,gl),(-1.05,-.6,.38,mt),(.6,1.05,.38,mt)): v,f=lathe(lambda p,t:np.c_[r*np.cos(p)*(0<t<1),r*np.sin(p)*(0<t<1),np.full_like(p,a+(b-a)*t)],80,12); mesh('f',v,f,m)
    tube([(0,0,-.7),(.08,0,-.2),(-.08,0,.2),(0,0,.7)],.035,mat('h',(1,.45,.1),emit=2.5))
def nevera():
    os.environ['BG']='x'; exec(open('/home/claude/s/bg2.py').read().split("if which=='cellar':")[0],globals())
    wh=mat('ne',(.78,.86,.92),.35,coat=.4); gl=mat('gl',(.62,.84,.92),.08,coat=1,emit=0); box3((0,6,2),(12,.3,14),wh); 
    for x in(-4.1,4.1): box3((x,2,2),(.3,10,14),wh)
    for z in(-1.72,2.55): box3((0,2.6,z),(8.2,7,.12),gl,.03); box3((0,-.9,z),(8.2,.10,.20),mat('bo',(.92,.94,.96),.2,coat=.6),.03)
    box3((0,5.8,4.9),(2.6,.12,.5),mat('luz',(1,.97,.88),emit=5),.1)
    g=mat('ver',(.10,.38,.10),.5); r=mat('roj',(.75,.06,.04),.25,coat=.6); am=mat('ama',(.92,.60,.10),.4)
    for x,y,h,m,c in((-2.7,4.4,2.6,pal[0],3),(-1.8,4.9,2.2,pal[2],1),(2.8,4.6,2.7,pal[1],3)): bottle(x,y,-1.65,h,.40,mat('b%d'%int(x*10),m,.15,coat=1),mat('c%d'%int(x*10),pal[c],.4))
    cyl(1.6,4.8,-1.65,-.4,.55,am); cyl(1.6,4.8,-.4,-.22,.58,mat('tp',(.85,.85,.88),.2,metal=1)); box3((-.2,5.0,-1.2),(1.5,.9,.8),mat('tu',(.35,.62,.75),.3,coat=.6),.12); box3((-.2,5.0,-.76),(1.6,1.0,.14),mat('tt',(.85,.25,.20),.4),.05)
    for x,rr in((-2.4,.55),(-1.3,.5),(.2,.55)): ell((x,4.5,3.1),(rr,rr,rr*.9),r); ell((x,4.4,3.6),(.12,.12,.06),g,n=12)
    ell((2.3,4.6,3.3),(1.1,.8,.75),g); L((0,2,8),4,900,(1,.98,.92),(0,3,0)); L((0,-7,3),5,420,(.85,.93,1),(0,3,0)); s=bpy.context.scene
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.5; s.cycles.samples=24; s.render.resolution_percentage=20 if draft else 58; render(s,'/home/claude/v/bg/nevera.png')
HD={'yogurt':(lambda:yogurt(''),e(lid=62,low=60,brow=(.13,-.09,.04),roll=8,pupil=.8),ms(-.07)),'yogurt_f':(lambda:yogurt(''),e(lid=60,brow=(.02,-.02,.10)),ms(.34)),
 'leche':(leche,e(lid=34,brow=(.05,-.04,.0),roll=8),ms(-.04)),'huevo':(huevo,e(lid=58,brow=(.02,-.02,.05)),ms(.14)),
 'phone':(lambda:phone(''),e(lid=40,brow=(.12,-.08,.02),roll=8),ms(-.05)),'cargador':(cargador,e(lid=52,brow=(-.03,.05,.02)),ms(-.10)),
 'cargador_f':(cargador,e(lid=60,brow=(.05,-.05,.07)),ms(.30)),
 'bateria':(bateria,e(lid=30,brow=(.0,.05,.05),roll=-6),ms(.22)),'tablet':(tablet,e(lid=44,brow=(.04,-.02,.05)),ms(.18)),
 'vela2c':(lambda:vela(.55,0),e(lid=36,brow=(-.09,.09,-.02),roll=-10),ms(-.12)),'vela2p':(lambda:vela(.55,1),e(lid=26,brow=(.0,.08,.05),roll=-4),ms(.16))}
if __name__=='__main__':
  for k in JOBS:
    if k=='nevera': nevera(); continue
    s=reset(); s.cycles.samples=12 if draft else 16; s.render.resolution_percentage=28 if draft else 70
    if k in('mano','fusible'): globals()[k](); render(s,OUT+k+'_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT+k+'.json','w')); continue
    mk,E,Ms=HD[k]; F=mk(); f=F.f
    bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
    Q=[('X',E,Ms['X'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be),('gL',dict(E,gaze=(-.8,0)),Ms['X'],be)]
    for q,EE,M,b in Q: F.parts(EE,M); render(s,f'{OUT}{k}_{q}.png',b); F.clear()
    json.dump(dict(bm=bm,be=be),open(f'{OUT}{k}.json','w'))
