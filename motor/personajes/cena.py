# personajes de "La cena": berenjena (abuela), zanahoria (hija), patata (yerno), rabano (nieto), pepino (novio), campana, flan, restaurante.  python3 cena.py trabajo... [-d]
_src=open('/tmp/frut.py').read().split("HD={'pera'")[0]
exec(_src)
def gafas(F,m,r=.30):
    f=F.f
    for q in(-1,1): yy=F.y(q*f['ex'],f['ez'])-.24; tube([(q*(f['ex']+.01)+r*math.cos(a),yy+.05*abs(math.cos(a)),f['ez']-.02+r*.93*math.sin(a)) for a in np.linspace(0,6.283,48,endpoint=False)],.02,m,closed=True,n=10)
def berenjena():
    f=dict(cx=0,ez=.20,ex=.30,re=.26,mz=-.40,mw=.29,lip=.04,iris=(.20,.42,.50),lash=1,bw=.034)
    def fn(p,t):
        z=-1.42+2.50*t
        r=1.06*math.sqrt(max(0,1-((z+.50)/.92)**2)) if z<-.50 else .60+.46*(.5+.5*math.cos(math.pi*min(1,(z+.50)/1.30)))
        if z>.70: r=.605*math.sqrt(max(0,1-((z-.70)/.38)**2.2))
        return np.c_[r*np.cos(p),r*.92*np.sin(p),np.full_like(p,z)]
    F=cuerpo(fn,f,(.085,.018,.13),(.15,.035,.22),320,280,.16,coat=1,sss=.05,bl=(.75,.12,.35),blq=.5,lid=(.33,.10,.42),l2=(.20,.05,.28),lip=(.75,.03,.08),brow=(.80,.80,.84))
    ell((0,F.y(0,-.08)-.03,-.08),(.085,.09,.075),F.mskin2)
    g=mat('cz',(.12,.34,.07),.5,coat=.3); tube([(0,0,1.02),(.03,0,1.25),(.14,0,1.42)],[.13,.09,.11],g)
    pl=mat('pl',(.90,.90,.94),.7,sheen=.5,bump=.4); random.seed(7)
    for i in range(64):
        a=random.uniform(0,6.283); b=random.uniform(.05,1.3); p=(.66*math.cos(a)*math.cos(b),.58*math.sin(a)*math.cos(b),.74+.36*math.sin(b))
        if p[1]<-.34 and p[2]<.92: continue
        ell(p,(.16,)*3,pl,n=12)
    for i in range(7): a=i*.898+.3; leaf((.10*math.cos(a),.10*math.sin(a),1.12),(math.cos(a),math.sin(a),-.05),.56,.20,g,droop=.55)
    gd=mat('gd',(.95,.62,.2),.2,metal=1); gafas(F,gd); collar(F,-.80,.05,.072,mat('pearl',(.95,.90,.86),.12,coat=1))
    for q in(-1,1): h=F.bvh.ray_cast(Vector((6*q,-.1,-.10)),Vector((-q,0,0)))[0]; ell((h.x+q*.04,-.16,-.16),(.085,.085,.10),mat('es',(.05,.55,.30),.1,coat=1),n=20)
    return F
def zanahoria():
    f=dict(cx=0,ez=.34,ex=.28,re=.25,mz=-.22,mw=.27,lip=.036,iris=(.12,.45,.22),lash=1,bw=.036)
    def fn(p,t):
        z=-1.50+2.40*t; r=.30+.62*min(1,(z+1.50)/1.75)**.75
        if z<-1.25: r*=math.sqrt(max(0,1-((-1.25-z)/.25)**2))
        if z>.45: r*=math.sqrt(max(0,1-((z-.45)/.45)**2.4))
        r*=1-.018*(.5+.5*math.sin(z*19))**6
        return np.c_[r*np.cos(p),r*.92*np.sin(p),np.full_like(p,z)]
    F=cuerpo(fn,f,(.86,.27,.03),(.93,.38,.07),320,320,.34,coat=.4,sss=.2,bl=(.95,.16,.12),blq=.55,lid=(.20,.55,.48),l2=(.90,.36,.08),lip=(.72,.03,.12),brow=(.28,.10,.02))
    ell((0,F.y(0,.06)-.03,.06),(.065,.075,.06),F.mskin2)
    g=[mat('hj%d'%i,c,.5,coat=.15) for i,c in enumerate(((.13,.42,.08),(.20,.52,.11)))]; random.seed(4)
    for i in range(20):
        a=i*2.4; q=.10+.016*i; b=(q*math.cos(a)*1.3,q*.8*math.sin(a),.84); d=(math.cos(a)*(.3+.05*i),.35*math.sin(a),1.05-.028*i); leaf(b,d,.78-.012*i,.16,g[i%2],droop=.55)
    gd=mat('gd',(.95,.62,.2),.18,metal=1)
    for q in(-1,1): x=q*F.bvh.ray_cast(Vector((6*q,-.1,.0)),Vector((-q,0,0)))[0].x*q; tube([(x+q*.02+.02*math.cos(a),-.16+.13*math.cos(a),-.14+.15*math.sin(a)) for a in np.linspace(0,6.283,40,endpoint=False)],.022,gd,closed=True,n=10)
    collar(F,-.72,.05,.045,mat('tq',(.05,.55,.60),.15,coat=1),38); return F
def patata():
    f=dict(cx=0,ez=.22,ex=.31,re=.255,mz=-.42,mw=.28,lip=.03,iris=(.30,.18,.06),bw=.055); rg=np.random.default_rng(8)
    def fn(p,t):
        q=2*t-1; r=1.06*max(0,1-abs(q)**2.3)**.5; z=-1.22+2.28*t
        r=r*(1+.045*np.sin(2*p+z*2.1)+.03*np.sin(3*p-z*3.3)-.06*(z>0)*z)
        return np.c_[r*np.cos(p),r*.90*np.sin(p),np.full_like(p,z)]
    def pinta(v,c):
        for i in range(60): p=v[rg.integers(len(v))]; d=np.linalg.norm(v-p,axis=1); k=(np.clip((rg.uniform(.014,.04)-d)/.016,0,1)*.55)[:,None]; c=c*(1-k)+np.array([.26,.14,.05])*k
        return c
    F=cuerpo(fn,f,(.60,.40,.18),(.72,.51,.26),320,280,.60,coat=.08,sss=.12,bl=(.92,.36,.22),blq=.5,pinta=pinta,lid=(.52,.33,.14),l2=(.70,.47,.23),lip=(.55,.20,.12),brow=(.10,.05,.02))
    ell((0,F.y(0,-.08)-.04,-.08),(.14,.13,.11),F.mskin2); bigote(F,-.22,.80,(.09,.045,.02))
    pe=mat('pe',(.09,.045,.02),.55,sheen=.3)
    for i in range(7): x=-.36+i*.12; z0=.98-.35*x*x; tube([(x,-.05,z0),(x*1.0+.10,-.22,z0+.16),(x+.30,-.30,z0+.06)],[.05,.045,.01],pe)
    pajarita(F,-.84,mat('co',(.08,.18,.60),.45,sheen=.3),1.05); return F
def rabano():
    f=dict(cx=0,ez=.16,ex=.33,re=.285,mz=-.40,mw=.27,lip=.028,iris=(.10,.35,.60),bw=.045)
    def fn(p,t):
        z=-1.45+2.35*t; r=1.0*math.sqrt(max(0,1-(max(-1,min(1,(z-.0)/.90)))**2)) if z>-.55 else .79*max(0,(z+1.45)/.90)**1.35
        return np.c_[r*np.cos(p),r*.92*np.sin(p),np.full_like(p,z)]
    def pinta(v,c): k=np.clip((-.62-v[:,2]+.05*np.sin(v[:,0]*14))/.30,0,1)[:,None]; return c*(1-k)+np.array([.93,.88,.86])*k
    F=cuerpo(fn,f,(.72,.03,.16),(.85,.07,.25),320,280,.24,coat=.7,sss=.2,bl=(1,.45,.45),blq=.5,pinta=pinta,lid=(.60,.03,.15),l2=(.90,.14,.32),lip=(.45,.02,.10),brow=(.10,.25,.05))
    ell((0,F.y(0,-.10)-.03,-.10),(.075,.08,.07),F.mskin2); g=[mat('hj%d'%i,c,.5,coat=.15) for i,c in enumerate(((.15,.46,.08),(.24,.58,.12)))]
    for i in range(9): x=-.34+i*.085; leaf((x,-.02,.84-.5*x*x),((i-4)*.16,-.05+.1*(i%2),1),.62+.14*(i%3)-.03*abs(i-4),.15,g[i%2],droop=.18)
    for q in(-1,1):
        for dx,dz in((0,0),(.10,.05),(.07,-.07)): x=q*(.52+dx); ell((x,F.y(x,-.20+dz)-.004,-.20+dz),(.018,.010,.018),mat('pc',(.40,.01,.06),.6),n=10)
    return F
def pepino():
    f=dict(cx=0,ez=.42,ex=.27,re=.245,mz=-.14,mw=.29,lip=.03,iris=(.05,.35,.65),bw=.055)
    def fn(p,t):
        z=-1.55+2.85*t; r=.80*max(0,1-abs(2*t-1)**4.5)**.5; r=r*(1+.012*np.cos(p*12)); return np.c_[r*np.cos(p),r*.92*np.sin(p),np.full_like(p,z)]
    def pinta(v,c): a=np.arctan2(v[:,1],v[:,0]); k=(np.clip(np.cos(a*12)-.55,0,1)*1.1*np.clip((abs(v[:,0])-.40)/.3,0,1))[:,None]; return c*(1-k)+np.array([.50,.66,.22])*k
    F=cuerpo(fn,f,(.09,.30,.06),(.20,.46,.11),340,320,.26,coat=.6,sss=.12,bl=(.90,.40,.25),blq=.35,pinta=pinta,lid=(.10,.30,.06),l2=(.24,.50,.13),lip=(.45,.18,.10),brow=(.02,.015,.01))
    ell((0,F.y(0,.14)-.03,.14),(.075,.085,.075),F.mskin2); nl=mat('tp',(.015,.012,.014),.18,coat=1)
    ell((0,.10,1.00),(.64,.56,.42),nl)
    for i in range(7): x=-.42+i*.14; tube([(x,-.20,1.16),(x+.03,-.56,1.34-.02*abs(i-3)),(x+.12,-.66,1.50-.05*abs(i-3)),(x+.24,-.46,1.60-.06*abs(i-3))],[.15,.16,.13,.03],nl)
    gd=mat('gd',(.95,.62,.2),.18,metal=1); collar(F,-.78,.14,.05,gd,40); y=F.y(0,-.95)-.08; ell((0,y,-.97),(.13,.04,.13),gd); return F
def plato(r=1.25): 
    w=mat('wp',(.94,.94,.96),.15,coat=1); v,f=lathe(lambda p,t:np.c_[r*t*np.cos(p),r*t*np.sin(p),np.full_like(p,-.55+(.10*max(0,(t-.6)/.4)))],90,30); mesh('pl',v,f,w); ell((0,0,-.58),(r*.7,r*.7,.05),w)
def tilt(a):
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        if o.type=='MESH': o.matrix_world=Matrix.Rotation(D(a),4,'X')@o.matrix_world
def campana(p=1):
    if p: plato()
    m=mat('sv',(.75,.77,.80),.10,metal=1); v,f=lathe(lambda p,t:np.c_[1.02*math.cos(t*1.5708)*np.cos(p),1.02*math.cos(t*1.5708)*np.sin(p),np.full_like(p,-.46+.95*math.sin(t*1.5708))],90,50); mesh('cp',v,f,m); ell((0,0,-.45),(1.06,1.06,.04),m); ell((0,0,.52),(.10,.10,.05),m); ell((0,0,.64),(.13,.13,.12),m)
def plato_f():
    plato(); y=mat('fl',(.90,.60,.18),.25,coat=.7,sss=.2); c=mat('cr',(.36,.10,.01),.08,coat=1)
    ell((0,0,-.475),(.80,.80,.05),c); rg=random.Random(2)
    for i in range(6): a=i*1.05+.4; rr=rg.uniform(.05,.28); ell((rr*math.cos(a),rr*math.sin(a),-.44),(rg.uniform(.13,.24),rg.uniform(.11,.19),.13),y,n=16)
    m=mat('sv',(.75,.77,.80),.12,metal=1); tube([(.35,-.25,-.36),(.9,-.5,-.25),(1.45,-.75,-.02)],[.035,.03,.045],m); ell((.20,-.18,-.38),(.22,.15,.04),m)
def rest():
    os.environ['BG']='x'; exec(open('/home/claude/s/bg2.py').read().split("if which=='cellar':")[0],globals())
    shell((.34,.05,.06),(.20,.09,.04)); cr=mat('cr2',(.88,.78,.60),.6); gd=mat('gd',(.95,.62,.2),.25,metal=1)
    box3((0,6.2,-.55),(14,.16,2.1),mat('zo',(.22,.09,.04),.45,coat=.4),.02); box3((0,6.1,.55),(14,.14,.10),gd,.02)
    for x in(-3.1,0,3.1):
        box3((x,6.2,2.4),(1.7,.12,2.3),gd,.05); box3((x,6.13,2.4),(1.5,.06,2.1),mat('no',(.04,.07,.20),emit=1.1),.01)
        for i in range(7): ell((x+random.uniform(-.65,.65),6.05,2.4+random.uniform(-.9,.9)),(.05,.02,.05),mat('lz',(1,.85,.5),emit=7),n=10)
    for x in(-1.55,1.55): ell((x,6.0,2.6),(.17,.15,.24),mat('ap',(1,.72,.35),emit=6)); cyl(x,6.0,2.1,2.4,.06,gd)
    for x in(-3.2,3.2,0):
        y=4.9; cyl(x,y,-1.6,-.55,.10,gd); cyl(x,y,-.62,-.52,.95,cr); cyl(x,y,-1.25,-.58,.95,cr,.90); cyl(x,y-.1,-.5,.05,.06,mat('ve',(.95,.92,.85),.5)); ell((x,y-.1,.16),(.05,.05,.11),mat('fu',(1,.60,.15),emit=22)); bottle(x+.45,y,-.5,.95,.14,mat('vn',(.03,.12,.05),.1,coat=1),gd)
    L((-3,-3,6),3,480,(1,.80,.58),(0,5,0)); L((4,-2,5),3,300,(1,.62,.42),(0,5,1)); L((0,3,6),3,160,(1,.85,.65),(0,6,2))
    s=bpy.context.scene; s.world.node_tree.nodes['Background'].inputs[1].default_value=.28; s.cycles.samples=24; s.render.resolution_percentage=58; render(s,OUT_+'restaurante.png')
HD={'berenjena':(berenjena,e(lid=38,brow=(-.06,.05,.00),roll=-8),ms(-.04)),'berenjena_r':(berenjena,e(lid=34,brow=(.03,.09,.05),roll=-2),ms(.20)),'berenjena_s':(berenjena,e(lid=78,low=64,brow=(.10,-.02,.12),pupil=.65),ms(-.12)),
'zanahoria':(zanahoria,e(lid=36,brow=(.03,.07,.04),roll=-4),ms(-.02)),'zanahoria_s':(zanahoria,e(lid=78,low=64,brow=(.10,-.02,.13),pupil=.6),ms(-.12)),
'patata':(patata,e(lid=36,brow=(.07,-.03,.03),roll=6),ms(-.06)),'patata_s':(patata,e(lid=78,low=64,brow=(.11,-.02,.13),pupil=.6),ms(-.14)),
'rabano':(rabano,e(lid=38,brow=(.02,.08,.03),roll=-4),ms(.12)),'pepino':(pepino,e(lid=30,brow=(.01,.10,.03),roll=-6),ms(.24))}
OB={'campana':campana,'tapa_c':lambda:campana(0),'plato_f':plato_f}
if 'rest' in _A: rest()
if 'brazos' in _A:
    for n,c in(('berenjena',(.15,.035,.22)),('zanahoria',(.90,.35,.06)),('patata',(.68,.47,.23)),('rabano',(.82,.06,.22)),('pepino',(.17,.42,.09))): brazos(n,c,.058,.4)
for n in [a for a in _A if a in OB]:
    s=reset(); s.cycles.samples=12 if draft else 24; s.render.resolution_percentage=28 if draft else 70; OB[n](); tilt(24); render(s,OUT_+n+'_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT_+n+'.json','w'))
for k in [a for a in _A if a in HD]:
    s=reset(); s.cycles.samples=12 if draft else 18; s.render.resolution_percentage=28 if draft else 70
    mk,E,Ms=HD[k]; F=mk(); f=F.f
    bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
    Q=[('X',E,Ms['X'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be),('gL',dict(E,gaze=(-.8,0)),Ms['X'],be)]
    for q,EE,M,b in Q: F.parts(EE,M); render(s,f'{OUT_}{k}_{q}.png',b); F.clear()
    json.dump(dict(bm=bm,be=be),open(f'{OUT_}{k}.json','w'))
