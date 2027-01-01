# La herencia, caps 2 a 4: gemelo, padrino, suegra, caja, factura, lapida, pala, cementerio
_src=open('/tmp/frut.py').read().split("HD={'pera'")[0]
exec(_src)
def sombre(F,x,z,c,cinta,alto=.5,ala=.95,r=.50,inc=(8,-7)):
    nl=mat('nl',c,.6,sheen=.25); rb=mat('rb2',cinta,.4)
    for g,m in((lambda p,t:np.c_[ala*math.sin(math.pi*t)**.35*np.cos(p)*(0<t<1),ala*.9*math.sin(math.pi*t)**.35*np.sin(p)*(0<t<1),(t-.5)*.09+.08*np.cos(p)**2],nl),(lambda p,t:np.c_[r*(1-(max(0,t-.9)/.1)**2)**.5*np.cos(p),r*(1-(max(0,t-.9)/.1)**2)**.5*np.sin(p),np.full_like(p,alto*t)],nl),(lambda p,t:np.c_[(r+.012)*np.cos(p)*(0<t<1),(r+.012)*np.sin(p)*(0<t<1),np.full_like(p,.04+.13*t)],rb)):
        v,ff=lathe(g,90,40); o=mesh('so',v,ff,m); o.location=(x,0,z); o.rotation_euler=(D(inc[0]),D(inc[1]),0)
def gemelo():
    F=sandia(1); sombre(F,0,.92,(.02,.02,.025),(.85,.60,.10)); gd=mat('gd',(.95,.62,.2),.18,metal=1); collar(F,-.80,.05,.055,gd,40); return F
def padrino():
    F=uva(); sombre(F,0,.80,(.03,.02,.05),(.60,.05,.15),alto=.85,ala=.85,r=.46,inc=(6,8)); bigote(F,-.17,.85,(.60,.58,.62)); pajarita(F,-.72,mat('pj2',(.92,.90,.88),.5),.9); return F
def suegra():
    F=pera(1)
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and o.location.length<1e-6 and o.name.split('.')[0] in('leaf',): bpy.data.objects.remove(o,do_unlink=True)
    pl=mat('pl',(.88,.88,.92),.7,sheen=.5,bump=.4); random.seed(7)
    for i in range(70):
        a=random.uniform(0,6.283); b=random.uniform(.15,1.45); p=(.60*math.cos(a)*math.cos(b),.56*math.sin(a)*math.cos(b),.82+.42*math.sin(b))
        if p[1]<-.38 and p[2]<.98: continue
        ell(p,(.17,)*3,pl,n=12)
    ell((0,-.05,1.38),(.27,.25,.23),pl); gd=mat('gd2',(.85,.55,.2),.2,metal=1); f=F.f
    for q in(-1,1): yy=F.y(q*f['ex'],f['ez'])-.24; tube([(q*(f['ex']+.01)+.30*math.cos(a),yy+.05*abs(math.cos(a)),f['ez']-.02+.28*math.sin(a)) for a in np.linspace(0,6.283,48,endpoint=False)],.018,gd,closed=True,n=10)
    sh=mat('sh',(.45,.12,.42),.95,sheen=.4,bump=.6)
    v,ff=lathe(lambda p,t:np.c_[(1.04+.06*t+.02*np.sin(p*30))*np.cos(p),(.98+.06*t+.02*np.sin(p*30))*np.sin(p),-.62-.75*t+.10*np.sin(p)],200,30); mesh('chal',v,ff,sh); return F
def madera(): return mat('md',(.30,.13,.05),.35,coat=.6)
def caja(ab=0):
    w=madera(); gd=mat('gd',(.95,.62,.2),.2,metal=1); P=[(-1.35,.0),(-.95,.42),(1.35,.28),(1.35,-.28),(-.95,-.42)]
    o=box3((0,0,-.55),(2.5,1.0,.95),w,.06); box3((0,-.50,-.22),(2.56,.06,.07),gd,.02); box3((0,-.50,-.90),(2.56,.06,.07),gd,.02)
    for x in(-.7,.7): tube([(x-.2,-.52,-.5),(x-.2,-.66,-.55),(x+.2,-.66,-.55),(x+.2,-.52,-.5)],.035,gd)
    if ab:
        box3((0,0,-.07),(2.36,.86,.02),mat('in',(.55,.04,.08),.9,sheen=.5),.01); o=box3((0,.62,.42),(2.55,.12,1.0),w,.05); o.rotation_euler=(D(-14),0,0); o=box3((0,.54,.42),(2.3,.05,.8),mat('in2',(.60,.05,.10),.9,sheen=.5),.04); o.rotation_euler=(D(-14),0,0)
    else:
        box3((0,0,.02),(2.62,1.08,.16),w,.06); box3((0,-.02,.13),(.10,.5,.06),gd,.01); box3((-.0,.05,.13),(.34,.10,.06),gd,.01)
def factura():
    box3((0,0,0),(1.7,.03,2.3),mat('pp',(.95,.93,.86),.8),.01); k=mat('tk',(.05,.05,.07),.6); rj=mat('tr',(.80,.03,.05),.5); g=mat('tg',(.6,.6,.62),.7)
    txt('FACTURA',(0,-.03,.82),.30,k); txt('Entierro de lujo',(0,-.03,.42),.20,k)
    for i in range(3): box3((-.1,-.03,.14-i*.17),(1.1-.2*(i%2),.01,.04),g,.002)
    txt('TOTAL',(0,-.03,-.50),.20,k); txt('TODO',(0,-.03,-.84),.40,rj)
def pala():
    w=mat('pw2',(.55,.30,.12),.6); m=mat('pm',(.55,.57,.60),.3,metal=.9); tube([(0,0,1.2),(0,0,-.5)],.055,w,sub=1); tube([(-.18,0,1.2),(.18,0,1.2)],.06,w,sub=1)
    v,ff=lathe(lambda p,t:np.c_[.36*math.sin(math.pi*min(1,.15+t*.85))**.5*np.cos(p),.05*np.sin(p),np.full_like(p,-.45-.85*t)],60,30); mesh('hj',v,ff,m)
def cementerio():
    os.environ['BG']='x'; exec(open('/home/claude/s/bg2.py').read().split("if which=='cellar':")[0],globals())
    box3((0,9,4),(30,.1,20),mat('ci',(.03,.06,.20),emit=1.0),.001); box3((0,0,-1.7),(20,16,.2),mat('cs',(.05,.13,.07),.95,bump=.8),.01); ell((2.1,8.7,4.6),(.85,.05,.85),mat('lu',(1,.95,.75),emit=4))
    for i in range(50): ell((random.uniform(-6,6),8.8,random.uniform(1.8,8)),(.03,.01,.03),mat('es%d'%(i%2),(.9,.95,1),emit=5),n=6)
    st=mat('pd',(.38,.42,.48),.85,bump=.5)
    for x,y,h in((-3.6,5,1.5),(-1.9,6,1.2),(.1,6.4,1.4),(1.9,5.8,1.1),(3.7,5,1.6)):
        box3((x,y,-1.6+h/2),(1.0,.25,h),st,.05); ell((x,y,-1.6+h),(.5,.125,.42),st); box3((x,y-.15,-1.6+h*.95),(.08,.05,.46),mat('cr',(.16,.18,.22),.8),.005); box3((x,y-.15,-1.52+h*.95),(.3,.05,.08),mat('cr',(.16,.18,.22),.8),.005)
    ir=mat('ir',(.02,.02,.03),.5)
    for i in range(30): x=-6+i*.41; tube([(x,7.6,-1.6),(x,7.6,.9)],.03,ir,sub=1,n=6); ell((x,7.6,.95),(.05,.05,.1),ir,n=8)
    tube([(-6,7.6,.5),(6,7.6,.5)],.035,ir,sub=1)
    for q,x in((1,-4.6),(-1,5.0)):
        tube([(x,7,-1.6),(x+.1*q,7,1),(x+.4*q,7,2.6),(x+1.0*q,7,3.8)],[.28,.2,.12,.03],ir); tube([(x+.1*q,7,1.2),(x+1.0*q,7,2.2),(x+1.5*q,7,2.3)],[.12,.07,.02],ir); tube([(x+.2*q,7,2),(x-.6*q,7,3.2)],[.09,.02],ir)
    L((3,-2,7),3,420,(.55,.68,1),(0,5,-1)); L((-4,2,2),2,60,(1,.6,.3),(-1,6,-1)); s=bpy.context.scene; s.world.node_tree.nodes['Background'].inputs[1].default_value=.30; s.cycles.samples=24; s.render.resolution_percentage=58; render(s,OUT_+'cementerio.png')
os.environ['BG']='x'
HD={'gemelo':(gemelo,e(lid=30,brow=(.02,.08,.04),roll=-4),ms(.16)),'padrino':(padrino,e(lid=34,brow=(.02,.07,.03),roll=-4),ms(.14)),'suegra':(suegra,e(lid=34,brow=(.05,.06,.05),roll=0),ms(.18)),
'jardinero_s':(lambda:kiwi(1),e(lid=72,low=62,brow=(.08,.0,.06),pupil=.7),ms(-.10)),'pine_s':(lambda:pine('x'),e(lid=78,low=66,brow=(.09,.0,.12),pupil=.6),ms(-.08)),'papa_r':(lambda:sandia(1),e(lid=40,brow=(.02,.09,.05),roll=-2),ms(.22))}
if 'cementerio' in _A: cementerio()
OB={'ataud':caja,'ataud_ab':lambda:caja(1),'factura':factura,'pala':pala}
for n in [a for a in _A if a in OB]:
    s=reset(); s.cycles.samples=12 if draft else 24; s.render.resolution_percentage=28 if draft else 70; OB[n](); render(s,OUT_+n+'_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT_+n+'.json','w'))
for k in [a for a in _A if a in HD]:
    s=reset(); s.cycles.samples=12 if draft else 18; s.render.resolution_percentage=28 if draft else 70
    mk,E,Ms=HD[k]; F=mk(); f=F.f
    bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
    Q=[('X',E,Ms['X'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be),('gL',dict(E,gaze=(-.8,0)),Ms['X'],be)]
    for q,EE,M,b in Q: F.parts(EE,M); render(s,f'{OUT_}{k}_{q}.png',b); F.clear()
    json.dump(dict(bm=bm,be=be),open(f'{OUT_}{k}.json','w'))
