import sys; _a=sys.argv[:]; exec(open('/home/claude/v/chars.py').read().split("if __name__")[0])
LI=lambda c,k:tuple(min(1,x*k) for x in c)
def arms(col,mode,rx=.85,z=-.35,w=.055):
    ar=mat('arm',col,.4,sss=.2)
    if mode=='up':
        for q in(-1,1): tube([(q*rx,-.2,z),(q*(rx+.3),-.5,z-.3),(q*(rx+.2),-.85,z+.15)],w,ar); hand((q*(rx+.18),-.9,z+.26),(-q*.3,0,1),ar,side=-q)
    if mode=='clasp':
        for q in(-1,1): tube([(q*rx,-.2,z),(q*(rx+.25),-.5,z-.5),(q*.35,-1.05,z-.55)],w,ar); hand((q*.2,-1.08,z-.52),(-q,0,.25),ar,side=q)
    if mode=='hip':
        for q in(-1,1): tube([(q*rx,-.2,z),(q*(rx+.42),-.4,z-.35),(q*(rx-.02),-.62,z-.68)],w,ar); hand((q*(rx-.1),-.66,z-.7),(-q,-.1,-.2),ar,side=q)
    if mode=='belly':
        for q in(-1,1): tube([(q*rx,-.2,z),(q*(rx+.28),-.55,z-.45),(q*.5,-1.12,z-.72)],w,ar); hand((q*.38,-1.16,z-.74),(-q,0,-.12),ar,side=q)
    if mode=='point':
        tube([(-rx,-.2,z),(-rx-.35,-.6,z-.35),(-rx-.12,-1.1,z+.0)],w,ar); hand((-rx-.08,-1.16,z+.1),(.35,-.3,.9),ar,mode='point',s=1.1)
        tube([(rx,-.2,z),(rx+.42,-.4,z-.35),(rx-.02,-.62,z-.68)],w,ar); hand((rx-.1,-.66,z-.7),(-1,-.1,-.2),ar)
def ball(rx,ry,z0,z1,p=2.3,dimp=0,low=1.):
    def fn(a,t):
        q=2*t-1; r=max(0,1-abs(q)**p)**(1/p)*(1-(1-low)*max(0,-q)); z=z0+(z1-z0)*t
        if dimp: z=z-dimp*math.exp(-(r/.28)**2)*(q>0)
        return np.c_[rx*r*np.cos(a),ry*r*np.sin(a),np.full_like(a,z)]
    return fn
def hat(cx,z,col,rib,brimr=.98,cr=.56,h=.52,tilt=(-4,5),dent=1):
    fe=mat('felt',col,.8,sheen=.15); rb=mat('rib',rib,.4)
    def brim(p,t): r=brimr*math.sin(math.pi*t)**.35 if 0<t<1 else 0; return np.c_[r*np.cos(p),r*.95*np.sin(p),(t-.5)*.07+.12*(r/brimr)**4*np.abs(np.cos(p))**2-.05*(r/brimr)**3*np.maximum(0,-np.sin(p))]
    def crown(p,t):
        r=cr*(1-.18*t) if t<.9 else cr*.84*math.sqrt(max(0,1-((t-.9)/.1)**2)); return np.c_[r*np.cos(p),r*np.sin(p),h*t-dent*.12*t**4*np.exp(-(r*np.cos(p)/.2)**2)]
    def band(p,t): r=cr*1.02*(math.sin(math.pi*t)**.1 if 0<t<1 else 0); return np.c_[r*np.cos(p),r*np.sin(p),np.full_like(p,.03+.12*t)]
    for g,m in((brim,fe),(crown,fe),(band,rb)):
        v,f=lathe(g,80,60); o=mesh('hat',v,f,m); o.location=(cx,0,z); o.rotation_euler=(D(tilt[0]),D(tilt[1]),0)
def tomato(pose):
    f=dict(cx=0,ez=.2,ex=.32,re=.275,mz=-.36,mw=.30,lip=.03,iris=(.30,.17,.05),bw=.05)
    v,fc=lathe(ball(1.1,.98,-1.1,.86,2.4,.16),240,200); a=np.arctan2(v[:,1],v[:,0]); k=1+.028*np.cos(a*6)*np.clip(v[:,2]+.2,0,1); v[:,0]*=k; v[:,1]*=k
    col=np.tile(np.array([.80,.055,.012]),(len(v),1)); g=np.clip((v[:,2]-.62)/.2,0,1)[:,None]*.45; col=col*(1-g)+np.array([.55,.35,.02])*g
    blushcol(col,v,f,0,(1,.25,.12),.5); m=mat('tm',(1,1,1),.16,sss=.2,sr=(1,.2,.1),attr='col',coat=.9); b=mesh('body',v,fc,m,cols=col)
    g=mat('leaf',(.07,.32,.045),.5,sss=.1)
    for i in range(6): a=2*math.pi*i/6+.3; leaf((.04*math.cos(a),.04*math.sin(a),.76),(math.cos(a),math.sin(a),.32),.72,.12,g,droop=.55)
    tube([(0,0,.72),(.02,0,.95),(.10,0,1.14)],[.07,.055,.075],g)
    F=Face(b,f); commons(F,m,mat('l2',(.70,.045,.012),.3,sss=.2),mat('lid',(.62,.035,.012),.3,sss=.2,coat=.4),mat('lip',(.40,.012,.01),.3,coat=.5),(.05,.015,.008))
    ell((0,F.y(0,-.06)-.03,-.06),(.09,.09,.08),F.mskin2)
    # corbata verde: disfraz de verdura
    ti=mat('tie',(.03,.22,.05),.5,sheen=.2)
    y=F.y(0,-.84)-.06
    for q in(-1,1):
        v2,f2=lathe(lambda p,t:np.c_[np.full_like(p,q*.34*t),(.02+.05*t)*np.cos(p)*(t<1),(.05+.12*t**.8)*np.sin(p)*(0<t<1)],30,20); o=mesh('bow',v2,f2,ti); o.location=(0,y,-.84)
    ell((0,y-.03,-.84),(.065,.06,.07),ti); arms((.70,.05,.012),'up',1.0); return F
def broccoli(pose):
    f=dict(cx=0,ez=.10,ex=.27,re=.235,mz=-.42,mw=.27,lip=.028,iris=(.45,.30,.04),bw=.075)
    def fn(p,t): z=-1.5+2.1*t; r=(.66+.20*(1-t)**2+.16*t**3)*(1-abs(2*t-1)**14)**.5*(1+.0*z); q=1+.03*np.cos(p*5+.6); return np.c_[r*q*np.cos(p),r*.92*q*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,220,200); col=np.tile(np.array([.36,.56,.13]),(len(v),1)); g=np.clip((v[:,2]-.1)/.5,0,1)[:,None]*.5; col=col*(1-g)+np.array([.10,.32,.05])*g
    blushcol(col,v,f,0,(.62,.55,.12),.4); m=mat('bc',(1,1,1),.5,sss=.2,sr=(.4,1,.2),attr='col',coat=.1,bump=.15); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    fl=[mat('fl%d'%i,c,.75,sss=.1,sr=(.3,1,.2),bump=.9) for i,c in enumerate(((.035,.20,.03),(.05,.27,.04),(.075,.33,.05)))]
    random.seed(4); base,bf=lathe(lambda p,t:np.c_[math.sin(math.pi*t)*np.cos(p),math.sin(math.pi*t)*np.sin(p),np.full_like(p,-math.cos(math.pi*t))],12,8)
    C=[]
    for i in range(46):
        a=i*2.39996; h=(i+.5)/46; rr=math.sqrt(1-(h*1.0)**2); C.append((1.12*rr*math.cos(a),.95*rr*math.sin(a),.62+.80*h,.34 if h>.25 else .30))
    for k in range(3):
        V=[];Fc=[];n=0
        for j,(x,y,z,r) in enumerate(C):
            if j%3!=k: continue
            for q in range(70):
                th=q*2.39996; hh=1-2*(q+.5)/70; s=math.sqrt(1-hh*hh); d=np.array([s*math.cos(th),s*math.sin(th),hh]); c=np.array([x,y,z])+d*r*.92
                V.append(base*r*random.uniform(.19,.27)+c); Fc+=[tuple(i+n for i in t) for t in bf]; n+=len(base)
        mesh('flo',np.concatenate(V),Fc,fl[k])
    for x,y,z,r in C: ell((x,y,z),(r*.95,)*3,fl[0],n=20)
    commons(F,m,mat('l2',(.30,.48,.10),.5,sss=.2),mat('lid',(.20,.38,.07),.5,sss=.2),mat('lip',(.16,.27,.05),.4),(.015,.07,.012))
    ell((0,F.y(0,-.13)-.03,-.13),(.11,.11,.09),F.mskin2)
    gd=mat('gd',(.95,.62,.2),.18,metal=1)
    for i in range(46):
        a=2*math.pi*i/46; h=F.bvh.ray_cast(Vector((6*math.cos(a),6*math.sin(a),-.92+.12*math.sin(a))),Vector((-math.cos(a),-math.sin(a),0)))
        if h[0]: ell(h[0]+Vector((math.cos(a),math.sin(a),0))*.03,(.058,.045,.045),gd,n=14)
    ell((0,F.y(0,-1.1)-.06,-1.12),(.13,.04,.13),gd); arms((.32,.50,.11),'point',.72,-.5,.065); return F
def cherry(pose):
    ev=pose=='evil'; f=dict(cx=0,ez=.12,ex=.31,re=.275,mz=-.40,mw=.27,lip=.034,iris=(.55,.30,.05) if not ev else (.12,.45,.40),lash=1,bw=.034)
    v,fc=lathe(ball(1.02,.95,-1.12,.80,2.15,.22),240,200); base=(.50,.008,.03) if not ev else (.27,.004,.03)
    col=np.tile(np.array(base),(len(v),1)); blushcol(col,v,f,0,(.95,.12,.16) if not ev else (.6,.03,.12),.5)
    m=mat('ch',(1,1,1),.12,sss=.15,sr=(1,.1,.1),attr='col',coat=1); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',LI(base,.9),.25,sss=.2),mat('lid',(.85,.25,.35) if not ev else (.10,.02,.12),.3,coat=.6),mat('lip',(.62,.05,.12) if not ev else (.03,.0,.012),.15,coat=1),(.03,.008,.008))
    st=mat('stem',(.20,.30,.05),.5); tube([(0,0,.55),(.03,0,.95),(.18,0,1.35),(.45,0,1.72)],[.05,.038,.036,.06],st); g=mat('leaf',(.07,.34,.05),.4,sss=.1,coat=.3); leaf((.2,0,1.38),(-1,-.25,.35),.62,.17,g,droop=.4)
    if ev:
        gd=mat('gd',(.95,.62,.2),.15,metal=1); pk=mat('gem',(.7,.02,.25),.05,coat=1); wh=mat('cream',(.97,.92,.86),.5,sss=.4)
        tube([(.42*math.cos(a),.40*math.sin(a),.80) for a in np.linspace(0,2*np.pi,48,endpoint=False)],.045,gd,closed=True)
        for i in range(9):
            a=2*math.pi*i/9-math.pi/2; tube([(.42*math.cos(a),.40*math.sin(a),.8),(.46*math.cos(a),.44*math.sin(a),1.10)],[.055,.012],gd,sub=1); ell((.47*math.cos(a),.45*math.sin(a),1.13),(.04,)*3,pk,n=14); 
        for ring,(rr,z,n,s) in enumerate(((1.02,-.86,15,.27),(1.18,-1.12,17,.31))):
            for i in range(n): a=2*math.pi*(i+ring*.5)/n; ell((rr*math.cos(a),rr*.93*math.sin(a),z),(s,s,s*.85),wh,n=28)
        arms(base,'hip',.95)
    else:
        bw=mat('bow',(.35,.62,.92),.5,sheen=.3)
        for q in(-1,1):
            v2,f2=lathe(lambda p,t:np.c_[np.full_like(p,q*.40*t),(.03+.09*t)*np.cos(p)*(t<1),(.05+.17*t**.8)*np.sin(p)*(0<t<1)],30,20); o=mesh('bow',v2,f2,bw); o.location=(-.45,-.42,.76); o.rotation_euler=(0,D(-22),0)
        ell((-.45,-.46,.76),(.08,.08,.085),bw); arms(base,'clasp',.92)
    return F
def avocado(pose):
    f=dict(cx=0,ez=.42,ex=.255,re=.235,mz=-.10,mw=.24,lip=.032,iris=(.28,.42,.08),lash=1,bw=.034)
    def fn(p,t):
        z=-1.45+2.75*t; r=(1.03-.42/(1+math.exp(-(t-.60)*9)))*max(0,1-abs(2*t-1)**3.0)**.46
        y=r*.9*np.sin(p); lim=-.60*r; y=np.where(y<lim,lim+(y-lim)*.22,y); return np.c_[r*np.cos(p),y,np.full_like(p,z)]
    v,fc=lathe(fn,320,260); t=(v[:,2]+1.45)/2.75; r=np.array([(1.03-.42/(1+math.exp(-(x-.60)*9)))*max(1e-3,1-abs(2*x-1)**3.0)**.46 for x in t]); sn=np.sqrt(np.clip(1-(v[:,0]/r)**2,0,1)); fr=(v[:,1]<0)
    e=np.where(fr,sn*.9,0); skin=np.array([.035,.085,.02]); g1=np.array([.30,.52,.06]); g2=np.array([.84,.80,.28]); col=np.tile(skin,(len(v),1))
    k=np.clip((e-.61)/.02,0,1)[:,None]; col=col*(1-k)+g1*k; k=np.clip((e-.64)/.13,0,1)[:,None]; k=k*(fr[:,None]); col=col*(1-k)+g2*k
    blushcol(col,v,f,0,(.95,.42,.22),.55,.14); m=mat('av',(1,1,1),.42,sss=.25,sr=(.8,1,.3),attr='col',coat=.25); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.76,.72,.22),.4,sss=.2),mat('lid',(.36,.55,.16),.35,sss=.2,coat=.3),mat('lip',(.72,.12,.14),.2,coat=1),(.06,.03,.01))
    ell((0,F.y(0,.16)-.02,.16),(.065,.075,.06),F.mskin2)
    pit=mat('pit',(.30,.10,.025),.22,sss=.1,coat=.8,bump=.08); ell((0,F.y(0,-.80)-.08,-.80),(.44,.40,.46),pit,n=60)
    pk=mat('band',(.95,.42,.55),.5,sheen=.3)
    for i in range(13):
        a=math.pi*(1.08+.84*i/12); h=F.bvh.ray_cast(Vector((4*math.cos(a),4*math.sin(a),.98)),Vector((-math.cos(a),-math.sin(a),0)))
        if h[0]: ell(h[0],(.075,.06,.075),pk,n=16)
    arms((.10,.20,.04),'belly',.86,-.25); return F
def orange(pose):
    f=dict(cx=0,ez=.14,ex=.30,re=.265,mz=-.42,mw=.28,lip=.03,iris=(.10,.28,.42),bw=.07)
    v,fc=lathe(ball(1.05,.98,-1.12,.90,2.1),240,200); col=np.tile(np.array([.95,.30,.008]),(len(v),1)); blushcol(col,v,f,0,(.95,.14,.04),.45)
    m=mat('or',(1,1,1),.33,sss=.2,sr=(1,.4,.1),attr='col',coat=.4,bump=.5); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.88,.27,.01),.4,sss=.2),mat('lid',(.78,.21,.01),.4,sss=.2),mat('lip',(.50,.10,.01),.35,coat=.4),(.05,.02,.008))
    ell((0,F.y(0,-.11)-.03,-.11),(.115,.115,.095),F.mskin2); hat(0,.66,(.17,.085,.035),(.03,.015,.01))
    co=mat('coat',(.46,.27,.12),.7,sheen=.2); A=120;Bn=24;vv=[];ff=[]
    for i in range(Bn):
        t=i/(Bn-1)
        for j in range(A): a=math.pi*(-.455+1.91*j/(A-1)); r=1.12+.10*t-.10*math.sin(math.pi*t)*0; vv.append((r*math.cos(a),r*.95*math.sin(a),-.80-1.0*t+.30*(abs(math.cos(a))**2)*(1-t)))
    for i in range(Bn-1):
        for j in range(A-1): k=i*A+j; ff.append((k,k+1,k+A+1,k+A))
    o=mesh('coat',vv,ff,co); o.modifiers.new('s','SOLIDIFY').thickness=.06
    tube([(x,y*1.02,z) for x,y,z in vv[:A:3]],.075,co,sub=2)
    arms((.46,.27,.12),'point',1.05,-.6,.085); return F
S2={
 'tomato':(lambda:tomato(''),e(lid=62,brow=(.11,-.10,.03),roll=10,pupil=.8),ms(-.05),{'L':(-.8,0),'R':(.8,0)}),
 'broccoli':(lambda:broccoli(''),e(lid=32,brow=(-.10,.05,-.05),roll=-14),ms(-.09),{'L':(-.7,0)}),
 'cherry_sad':(lambda:cherry('sad'),e(lid=48,brow=(.13,-.09,.02),roll=14),ms(-.11),{'L':(0,-.8)}),
 'cherry_evil':(lambda:cherry('evil'),e(lid=26,brow=(-.06,.10,.0),roll=-10),ms(.07),{'L':(-.8,0)}),
 'avocado':(lambda:avocado(''),e(lid=60,brow=(.10,-.06,.05),roll=8,pupil=.85),ms(-.05),{'L':(0,-.85)}),
 'orange':(lambda:orange(''),e(lid=22,brow=(-.05,.05,-.04),roll=-6),ms(-.05),{'L':(-.8,0)}),
 'lemon_evil':(lambda:lemon('proud'),e(lid=24,brow=(-.07,.10,.02),roll=-10),ms(.06),{'L':(-.8,0)}),
}
if __name__=='__main__':
    args=_a[1:]; draft='-d' in args
    for n in [a for a in args if a!='-d'] or list(S2):
        s=reset(); s.cycles.samples=24; mk,E,Ms,gz=S2[n]; F=mk(); f=F.f
        if draft: s.render.resolution_percentage=30; s.cycles.samples=16
        bm=box(s,f['cx']-f['mw']*1.45,f['cx']+f['mw']*1.45,f['mz']-f['mw']*1.05,f['mz']+f['mw']*.72); be=box(s,f['cx']-f['ex']-f['re']*1.75,f['cx']+f['ex']+f['re']*1.75,f['ez']-f['re']*1.25,f['ez']+f['re']*2.0)
        keys=[('A',E,Ms['A'],None)] if draft else [('X',E,Ms['X'],None)]+[(k,E,Ms[k],bm) for k in 'AEOW']+[('blink',dict(E,blink=1),Ms['X'],be)]+[('g'+k,dict(E,gaze=g),Ms['X'],be) for k,g in gz.items()]
        for k,EE,M,b in keys: F.parts(EE,M); render(s,f'{"/tmp/d_" if draft else OUT}{n}_{k}.png',b); F.clear()
        if not draft: json.dump(dict(bm=bm,be=be),open(f'{OUT}{n}.json','w'))
