# Vídeo suelto "La vela": python3 vela.py trabajo...   (vela1 vela2 vela3 vela3t nina nina_f nina_brazos bombilla manta mesilla cajon) [-d borrador]
import sys; _h=[a for a in sys.argv[1:] if a!='-d']; draft='-d' in sys.argv; sys.argv=['x']
exec(open('/home/claude/s/chars3.py').read().split("S3={")[0])
def arms(*a,**k): pass
W,H=1620,2160; OUT='/tmp/dv/' if draft else '/tmp/rv/'; os.makedirs(OUT,exist_ok=True); TZ=1.45; off=lambda z:z+TZ
def vela(top,luz):
    f=dict(cx=0,ez=top-.62,ex=.27,re=.24,mz=top-1.06,mw=.25,lip=.028,iris=(.42,.20,.05),bw=.042)
    rg=np.random.default_rng(int(top*100)+300); dr=[(rg.uniform(-3.1,3.1),rg.uniform(.10,.5)*(1 if top>.5 else .7),rg.uniform(.07,.12)) for _ in range(13)]
    R=.70; z0=-1.16
    def fn(p,t):
        q=2*t-1; z=z0+(top-z0)*t; r=R*max(0,1-abs(q)**22)**.25
        if t>.9: z=z-.13*math.exp(-(r/.42)**2)*(q>.98)
        b=0
        for a,l,w in dr:
            if abs(math.cos(a))<.55 and math.sin(a)<0: l=min(l,.16)
            d=np.angle(np.exp(1j*(p-a))); b=b+.075*np.exp(-(d*R/w)**2)*(1/(1+math.exp((top-l-z)/.02)))
        r=r+b*(r>.2); return np.c_[r*np.cos(p),r*np.sin(p)*.95,np.full_like(p,z)]
    v,fc=lathe(fn,320,300); g=np.clip((v[:,2]-(top-.9))/.9,0,1)[:,None]; col=np.array([.90,.72,.50])*(1-g)+np.array([1.,.80,.50])*g
    blushcol(col,v,f,0,(.95,.36,.22),.55,.13); m=mat('cera',(1,1,1),.38,sss=.4,sr=(1,.45,.2),attr='col',coat=.25); p_=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; p_.inputs['Emission Color'].default_value=(1,.45,.12,1); p_.inputs['Emission Strength'].default_value=.10*luz
    b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.88,.66,.42),.4,sss=.3),mat('lid',(.86,.55,.32),.4,sss=.3),mat('lip',(.55,.16,.08),.35,coat=.4),(.10,.04,.015))
    ell((0,F.y(0,top-.80)-.02,top-.80),(.06,.07,.055),F.mskin2)
    tube([(0,0,top-.16),(.01,0,top),(.05,0,top+.13)],[.035,.03,.022],mat('mecha',(.03,.02,.02),.9))
    gd=mat('gd',(.90,.55,.18),.24,metal=1); ce=m2=mat('ce2',(.92,.74,.50),.4,sss=.4,coat=.2)
    v,ff=lathe(lambda p,t:np.c_[1.02*math.sin(math.pi*t)**.25*np.cos(p)*(0<t<1),.95*math.sin(math.pi*t)**.25*np.sin(p)*(0<t<1),np.full_like(p,-1.27+.10*t)],100,30); mesh('pl',v,ff,gd)
    tube([(1.03*math.cos(a),.96*math.sin(a),-1.15) for a in np.linspace(0,6.283,80,endpoint=False)],.05,gd,closed=True)
    tube([(1.22+.21*math.cos(a),-.1,-1.05+.21*math.sin(a)) for a in np.linspace(0,6.283,50,endpoint=False)],.045,gd,closed=True)
    for i in range(10 if top<.5 else 5): a=rg.uniform(-2.9,-.2); ell((.74*math.cos(a),.72*math.sin(a),-1.12),(rg.uniform(.12,.22),.12,rg.uniform(.04,.08)),ce,n=24)
    return F
def lagrima(F,sd=1):
    f=F.f; x=sd*(f['ex']+.05); z=f['ez']-f['re']*1.30; y=F.y(x,z); w=mat('ag',(.55,.80,1),.03,coat=1,alpha=.75)
    ell((x,y-.03,z-.03),(.052,.04,.075),w,n=30); tube([(x,y-.02,z+.02),(x-.005,F.y(x,z+.1)-.02,z+.11)],[.035,.008],w)
def nina():
    f=dict(cx=0,ez=.18,ex=.33,re=.285,mz=-.36,mw=.25,lip=.028,iris=(.22,.12,.05),lash=1,bw=.034)
    sk=np.array([.88,.50,.33])
    def fn(p,t):
        q=2*t-1; r=max(0,1-abs(q)**2.35)**(1/2.2); z=-.78+1.92*t; k=1-.10*max(0,-q); return np.c_[1.0*k*r*np.cos(p),.90*k*r*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,240,200); col=np.tile(sk,(len(v),1)); blushcol(col,v,f,0,(.95,.24,.20),.6,.16)
    m=mat('piel',(1,1,1),.42,sss=.3,sr=(1,.35,.2),attr='col',coat=.12); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.86,.47,.31),.42,sss=.3),mat('lid',(.84,.42,.29),.42,sss=.3),mat('lip',(.72,.17,.16),.3,coat=.4),(.05,.02,.012))
    ell((0,F.y(0,-.08)-.02,-.08),(.075,.075,.06),F.mskin2)
    h=mat('pelo',(.13,.045,.018),.42,sheen=.15,coat=.25); rb=mat('goma',(.95,.55,.10),.4,sheen=.3)
    # casco de pelo: detras y arriba, con la cara abierta
    def ca(p,t):
        q=2*t-1; r=max(0,1-abs(q)**2.4)**(1/2.2); w=1+.012*np.cos(p*26); return np.c_[1.09*r*w*np.cos(p),.98*r*w*np.sin(p)+.10,np.full_like(p,-.62+1.90*t)]
    v,ff=lathe(ca,300,200); keep=~((v[:,1]<-.02)&(v[:,2]<.62+.10*np.cos(v[:,0]*2)))
    ff=[q for q in ff if all(keep[i] for i in q)]; o=mesh('pelo',v,ff,h); o.modifiers.new('s','SOLIDIFY').thickness=.05
    for i in range(9):   # flequillo
        x=-.74+i*.185; z=.93-.42*(x/1.0)**2; x2=x*1.16; z2=.69-.27*abs(x)**1.6+(.03 if i%2 else 0); y1=F.y(x*.9,z-.02); y2=F.y(min(.93,max(-.93,x2)),z2)
        tube([(x*.55,-.36,1.22),(x*.85,y1-.09,z),(x2,(y2 if abs(x2)<.93 else -.2)-.06,z2)],[.10,.135,.045],h,n=16)
    ell((0,-.06,.86),(.90,.84,.50),h,n=70)
    for q in(-1,1):
        tube([(q*.93,-.12,.62),(q*1.02,-.18,.25),(q*.99,-.20,-.10)],[.12,.12,.05],h)
        ell((q*1.10,.02,.62),(.12,.14,.14),rb); tube([(q*1.16,.0,.62),(q*1.42,-.05,.46),(q*1.50,-.08,.08),(q*1.40,-.08,-.26)],[.13,.24,.22,.05],h,n=20)
    pj=mat('pj',(1,1,1),.85,attr='col',sheen=.3,bump=.15)
    def bo(p,t): z=-1.62+1.02*t; r=(.66-.22*t)*max(0,1-abs(2*t-1)**12)**.2; return np.c_[r*np.cos(p),r*.85*np.sin(p),np.full_like(p,z)]
    v,ff=lathe(bo,260,160); c=np.tile(np.array([.16,.45,.62]),(len(v),1)); a=np.arctan2(v[:,1],v[:,0]); rg=np.random.default_rng(3)
    for i in range(46): p=v[rg.integers(len(v))]; d=np.linalg.norm(v-p,axis=1); k=np.clip((.055-d)/.012,0,1)[:,None]; c=c*(1-k)+np.array([1,.80,.30])*k
    mesh('pj',v,ff,pj,cols=c); tube([(.44*math.cos(a),.38*math.sin(a),-.70) for a in np.linspace(0,6.283,50,endpoint=False)],.06,mat('cu',(.95,.90,.80),.8,sheen=.3),closed=True)
    return F
def bombilla():
    f=dict(cx=0,ez=.42,ex=.30,re=.25,mz=-.10,mw=.30,lip=.028,iris=(.08,.30,.62),bw=.055)
    def fn(p,t):
        z=-.95+2.15*t; c=.36; R=.86
        s=max(0,R*R-(z-c)**2)**.5 if z>c-.55 else 0; n=.36+.32*(1/(1+math.exp(-(z+.28)/.085))) if z<c-.3 else 0
        r=max(s,n if z<c-.3 else 0)*(max(0,1-abs(2*t-1)**60))**.3; return np.c_[r*np.cos(p),r*.94*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,260,260); g=np.clip((v[:,2]+.6)/1.4,0,1)[:,None]; col=np.array([1,.62,.16])*(1-g)+np.array([1,.86,.42])*g; blushcol(col,v,f,0,(1,.42,.14),.5)
    m=mat('vid',(1,1,1),.10,sss=.1,attr='col',coat=1); p=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; at=[n for n in m.node_tree.nodes if n.type=='ATTRIBUTE'][0]; m.node_tree.links.new(at.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.42
    b=mesh('body',v,fc,m,cols=col); F=Face(b,f); commons(F,m,mat('l2',(.98,.72,.28),.2,coat=.6),mat('lid',(.95,.58,.14),.2,coat=.6),mat('lip',(.60,.22,.04),.3),(.16,.07,.02))
    mt=mat('mt',(.74,.76,.80),.16,metal=1)
    v,ff=lathe(lambda p,t:np.c_[(.43+.035*np.sin(t*4*6.283+p))*np.cos(p)*(0<t<1),(.43+.035*np.sin(t*4*6.283+p))*np.sin(p)*(0<t<1),np.full_like(p,-1.18+.50*t)],100,90); mesh('ro',v,ff,mt); ell((0,0,-1.17),(.30,.30,.10),mat('ng',(.03,.03,.04),.4)); 
    return F
def manta():
    a=mat('ma',(1,1,1),.95,attr='col',sheen=.35,bump=.35)
    def g(x0,x1,z0,z1,y,fn,m,cf):
        X=np.linspace(x0,x1,220); Z=np.linspace(z0,z1,160); v=[];c=[]
        for z in Z:
            for x in X: d=fn(x,z); v.append((x,y-d,z+(.05*math.sin(x*2.1+.6)+.03*math.sin(x*5.2)))); c.append(cf(x,z))
        n=len(X); f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(Z)-1) for i in range(n-1)]; return mesh('m',v,f,m,cols=np.array(c))
    C=[(.62,.16,.22),(.92,.62,.22),(.20,.42,.58),(.80,.74,.62)]
    q=.52
    def fn(x,z): u=((x+9)/q)%1; w=((z+9)/q)%1; return .20*(abs(math.sin(math.pi*u))*abs(math.sin(math.pi*w)))**.45+.05*math.sin(x*1.3)
    g(-1.75,1.75,-2.4,.0,0,fn,a,lambda x,z:C[(int((x+9)/q)+2*int((z+9)/q))%4])
    tube([(x,-.12,.02+.05*math.sin(x*2.1+.6)+.03*math.sin(x*5.2)) for x in np.linspace(-1.75,1.75,60)],.15,mat('sa',(.90,.88,.86),.9,sheen=.3,bump=.2),sub=1)
def mesilla():
    exec(open('/home/claude/v/bg.py').read().split("def box3")[1].join(["def box3",""]).split("def archpts")[0],globals())
    w=mat('wd',(.34,.15,.06),.45,coat=.2); k=mat('w2',(.26,.11,.045),.5,coat=.2); gd=mat('gd',(.95,.62,.2),.2,metal=1)
    box3((0,0,1.0),(2.5,1.5,.16),w,.05); box3((0,.05,-.6),(2.2,1.3,3.1),k,.04); box3((0,-.62,.42),(1.95,.10,.72),w,.05); ell((0,-.74,.42),(.11,.09,.11),gd); box3((0,-.62,-.55),(1.95,.10,.95),w,.05)
def cajon():
    global which; os.environ['BG']='x'; src=open('/home/claude/s/bg2.py').read(); exec(src.split("if which=='cellar':")[0],globals())
    w=mat('wd2',(.40,.20,.09),.55,coat=.15); d=mat('wd3',(.30,.14,.06),.6)
    box3((0,6,1.5),(9,.3,9),d); box3((0,2,-1.72),(9,9,.2),w)
    for x in(-3.35,3.35): box3((x,2,1.5),(.3,9,9),w)
    for z in(.2,1.9,3.6): box3((0,5.83,z),(9,.02,.03),mat('ln',(.12,.05,.02),.8),.003)
    for i,(x,y,l,a) in enumerate(((-1.9,4.3,2.4,20),(-1.5,4.8,2.2,-12),(2.0,4.6,2.0,35))):
        c,s_=math.cos(D(a)),math.sin(D(a)); tube([(x-c*l/2,y-s_*.6,-1.48),(x+c*l/2,y+s_*.6,-1.48)],.12,mat('lp%d'%i,pal[i],.3,coat=.4),sub=1); ell((x+c*l/2,y+s_*.6,-1.48),(.22,.11,.11),mat('mad',(.9,.68,.42),.7))
    cyl(2.3,4.9,-1.6,-.4,.42,mat('hi',(.12,.42,.60),.9)); cyl(2.3,4.9,-1.62,-1.5,.55,w); cyl(2.3,4.9,-.45,-.32,.55,w)
    cyl(-2.5,5.1,-1.6,-.2,.30,mat('pi',(.08,.09,.11),.3,coat=.6)); cyl(-2.5,5.1,-.55,-.2,.305,mat('pc',(.92,.55,.15),.25,metal=1)); cyl(-2.5,5.1,-.2,-.1,.1,mat('pm',(.8,.8,.82),.2,metal=1))
    for x,y,c in((-1.0,3.2,0),(1.2,3.4,1),(.9,3.0,4),(-.4,4.6,2),(1.5,5.0,5)): ell((x,y,-1.57),(.24,.24,.06),mat('bt',pal[c],.25,coat=.6))
    L((-1.5,1,6.5),2.5,650,(1,.80,.60),(0,4,-1)); L((0,-6,3),4,200,(.9,.8,1),(0,4,0)); s=bpy.context.scene
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.3; s.cycles.samples=26; s.render.resolution_percentage=60
    render(s,'/home/claude/v/bg/cajon.png')
S=ms(.12); T=ms(-.10)
HD={'vela1':(lambda:vela(1.12,1),e(lid=48,brow=(.06,-.03,.03)),S),'vela2':(lambda:vela(.55,1),e(lid=48,brow=(.07,-.04,.03)),S),'vela3':(lambda:vela(.05,1),e(lid=48,brow=(.08,-.04,.03)),S),
 'vela3t':(lambda:vela(.05,0),e(lid=42,brow=(.14,-.09,.02),roll=14,gaze=(0,-.15)),T),
 'nina':(nina,e(lid=60,brow=(.05,-.08,-.03),roll=8),ms(-.08)),'nina_f':(nina,e(lid=54,brow=(.03,-.075,.0)),ms(.30)),
 'bombilla':(bombilla,e(lid=34,brow=(-.05,.09,.02),roll=-8),ms(.10))}
for k in _h:
    if k=='cajon': cajon(); continue
    s=reset(); s.cycles.samples=14 if draft else 22; s.render.resolution_percentage=75
    if draft: s.render.resolution_percentage=30
    if k in('manta','mesilla'): globals()[k](); render(s,OUT+k+'_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT+k+'.json','w')); continue
    if k=='nina_brazos':
        for part in('upper','fore'):
            s=reset(); s.cycles.samples=22; s.render.resolution_percentage=75; m=mat('mg',(.16,.45,.62),.85,sheen=.3); p=mat('mn',(.88,.50,.33),.42,sss=.3,sr=(1,.35,.2))
            if part=='upper': tube([(0,0,off(0)),(0,0,off(-.27)),(0,0,off(-.54))],[.12,.115,.11],m,n=24)
            else: tube([(0,0,off(0)),(0,0,off(-.20)),(0,0,off(-.40))],[.11,.115,.13],m,n=24); tube([(0,0,off(-.38)),(0,0,off(-.52))],.075,p); hand((0,-.02,off(-.58)),(0,0,-1),p,s=1.1)
            render(s,f'{OUT}nina_{part}.png',(.3,.7,0,1))
        continue
    mk,E,Ms=HD[k]; F=mk(); f=F.f
    if k=='vela3t': lagrima(F)
    bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
    Q=[('X',E,Ms['X'],None)] if draft else [('X',E,Ms['X'],None)]+[(q,E,Ms[q],bm) for q in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be),('gL',dict(E,gaze=(-.8,0)),Ms['X'],be)]
    for q,EE,M,b in Q: F.parts(EE,M); render(s,f'{OUT}{k}_{q}.png',b); F.clear()
    json.dump(dict(bm=bm,be=be),open(f'{OUT}{k}.json','w'))
