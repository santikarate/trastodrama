import sys; _b=sys.argv[:]; exec(open('/home/claude/s/chars2.py').read().split("S2={")[0])
def sbox(w,d,z0,z1,n=6,p=9,taper=0):
    def fn(a,t):
        q=2*t-1; r=max(0,1-abs(q)**p)**(1/p); c,s=np.cos(a),np.sin(a); k=(np.abs(c)**n+np.abs(s)**n)**(-1/n); w1=w*(1+taper*q)
        return np.c_[w1*r*k*c,d*(1+taper*q)*r*k*s,np.full_like(a,z0+(z1-z0)*t)]
    return fn
def txt(s_,loc,size,m,rot=(90,0,0)):
    c=bpy.data.curves.new('t','FONT'); c.body=s_; c.size=size; c.extrude=.006; c.align_x='CENTER'; c.align_y='CENTER'
    try: c.font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
    except Exception: pass
    o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=[D(x) for x in rot]; c.materials.append(m); return o
def front(v,x0,x1,z0,z1,soft=.012): 
    f=lambda a:np.clip(a/soft+.5,0,1); return (f(v[:,0]-x0)*f(x1-v[:,0])*f(v[:,2]-z0)*f(z1-v[:,2])*(v[:,1]<-.02))[:,None]
def sock(pose):
    f=dict(cx=-.05,ez=.42,ex=.29,re=.265,mz=-.16,mw=.28,lip=.03,iris=(.12,.36,.60),bw=.05)
    def fn(p,t):
        z=-1.35+2.6*t; r=.80*max(0,1-abs(2*t-1)**7)**.3*(1-.04*math.sin(t*9)); 
        if t>.80: r*=1.07
        x=-.05+.10*math.sin(t*3); return np.c_[x+r*np.cos(p),r*.86*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,300,260); z=v[:,2]; a=np.arctan2(v[:,1],v[:,0]); k=1+.014*np.cos(a*46)*(z>.74); v[:,0]*=k; v[:,1]*=k
    A=np.array([.10,.30,.62]);Bb=np.array([.93,.88,.78]);R=np.array([.80,.10,.07]); col=np.tile(A,(len(v),1))
    for z0,z1,c in((.92,1.02,R),(.76,.84,Bb),(-.62,-.48,Bb),(-.92,-.78,R),(-1.2,-1.06,Bb)): k=(np.clip((z-z0)/.012,0,1)*np.clip((z1-z)/.012,0,1))[:,None]; col=col*(1-k)+c*k
    blushcol(col,v,f,0,(.75,.32,.42),.5); m=mat('sk',(1,1,1),.95,sss=.05,attr='col',sheen=.25,bump=.7); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.09,.27,.56),.9),mat('lid',(.07,.22,.48),.9,sheen=.2),mat('lip',(.05,.13,.30),.7),(.03,.03,.07))
    ell((-.05,F.y(-.05,.14)-.03,.14),(.09,.09,.08),F.mskin2)
    ell((.45,-.35,-1.18),(.85,.62,.40),mat('ft',(.10,.30,.62),.95,sheen=.25,bump=.7),n=60); ell((1.02,-.42,-1.16),(.36,.50,.34),mat('toe',(.80,.10,.07),.95,sheen=.25,bump=.7),n=50)
    pt=mat('pt',(.90,.62,.10),.9,sheen=.2); th=mat('th',(.95,.9,.8),.8)
    y=F.y(.40,-.52)-.0; ell((.42,y,-.62),(.17,.05,.17),pt,rot=(0,0,D(32)))
    arms((.10,.30,.62),'up',.72,-.35,.06); return F
def washer(pose):
    f=dict(cx=0,ez=.52,ex=.34,re=.235,mz=.10,mw=.27,lip=.028,iris=(.35,.38,.42),bw=.06)
    v,fc=lathe(sbox(1.12,.85,-1.5,1.15,7,14),320,220); col=np.tile(np.array([.80,.82,.84]),(len(v),1)); k=front(v,-1.3,1.3,.86,.885); col=col*(1-k)+np.array([.2,.22,.25])*k
    m=mat('ws',(1,1,1),.22,attr='col',coat=.6); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.70,.72,.75),.3,coat=.4),mat('lid',(.52,.56,.62),.3,coat=.4),mat('lip',(.25,.28,.33),.4),(.10,.11,.13))
    y=F.y(0,-.72); ch=mat('chr',(.75,.77,.80),.12,metal=1); gl=mat('gls',(.015,.03,.06),.03,coat=1)
    tube([(.56*math.cos(a),y-.05,-.76+.56*math.sin(a)) for a in np.linspace(0,2*np.pi,72,endpoint=False)],.085,ch,closed=True); ell((0,y+.02,-.76),(.52,.16,.52),gl,n=60)
    for x,z,c in((-.2,-.86,(.75,.12,.1)),(.16,-.92,(.9,.75,.2)),(.02,-.68,(.2,.45,.75)),(.26,-.66,(.85,.85,.8))): ell((x,y-.12,z),(.15,.05,.09),mat('cl',c,.6),rot=(0,D(x*200),0))
    kn=mat('kn',(.16,.18,.21),.3,coat=.5); yy=F.y(.6,1.0)
    for x in(.55,.82): 
        vv,ff=lathe(lambda p,t:np.c_[.095*np.cos(p)*(0<t<1),np.full_like(p,-.12*t),.095*np.sin(p)*(0<t<1)],40,12); o=mesh('kn',vv,ff,kn); o.location=(x,yy,1.0)
    ell((-.72,yy-.01,1.0),(.05,.03,.05),mat('led',(1,.05,.03),emit=6)); ell((-.56,yy-.01,1.0),(.05,.03,.05),mat('led2',(.1,1,.2),emit=3)); return F
def phone(pose):
    f=dict(cx=0,ez=.32,ex=.29,re=.265,mz=-.28,mw=.27,lip=.028,iris=(.05,.40,.65),bw=.05)
    v,fc=lathe(sbox(.92,.24,-1.5,1.35,4.5,9),420,360); col=np.tile(np.array([.02,.022,.03]),(len(v),1))
    k=front(v,-.80,.80,-1.34,1.20); g=np.clip((v[:,2]+1.3)/2.5,0,1)[:,None]; scr=np.array([.22,.06,.50])*(1-g)+np.array([.07,.38,.75])*g; col=col*(1-k)+scr*k
    blushcol(col,v,f,0,(.85,.2,.5),.5); m=mat('ph',(1,1,1),.10,attr='col',coat=1); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.10,.30,.68),.2,coat=.5),mat('lid',(.08,.24,.60),.2,coat=.5),mat('lip',(.03,.05,.22),.3),(.01,.012,.03))
    y=F.y(0,.9)-.012; w=mat('wh',(1,1,1),emit=1.2); r=mat('rd',(1,.05,.03),emit=5)
    P=[(-.20,.86),(.20,.86),(.20,1.04),(-.20,1.04)]; Q=[]
    for (a,b_),(c,d) in zip(P,P[1:]+P[:1]): Q+=[(a+(c-a)*t,y,b_+(d-b_)*t) for t in(0,.25,.5,.75)]
    tube(Q,.014,w,closed=True,n=8); ell((.235,y,.95),(.02,.015,.045),w); ell((-.155,y,.95),(.026,.012,.065),r); txt('2%',(-.42,y,.95),.17,r)
    arms((.03,.033,.045),'up',.86,-.4,.055); return F
def oldphone(pose):
    f=dict(cx=0,ez=.50,ex=.27,re=.23,mz=.02,mw=.25,lip=.028,iris=(.45,.30,.10),bw=.07)
    def fn(p,t): return sbox(.90,.42,-1.55,1.15,3.4,6)(p,t)
    v,fc=lathe(fn,320,260); col=np.tile(np.array([.09,.13,.22]),(len(v),1)); k=front(v,-.70,.70,-.26,.92,.03); col=col*(1-k)+np.array([.42,.52,.20])*k
    blushcol(col,v,f,0,(.6,.5,.1),.35); m=mat('op',(1,1,1),.42,attr='col',coat=.2); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.38,.47,.18),.4),mat('lid',(.27,.35,.12),.4),mat('lip',(.14,.19,.06),.4),(.75,.75,.72))
    ell((0,F.y(0,.24)-.03,.24),(.10,.10,.085),F.mskin2); bt=mat('bt',(.72,.75,.80),.4,coat=.3); dk=mat('dk2',(.05,.06,.09),.5)
    n=0
    for r in range(4):
        for c in range(3): x=(c-1)*.42; z=-.50-r*.24; y=F.y(x,z); ell((x,y-.01,z),(.165,.07,.085),bt); txt('123456789*0#'[n],(x,y-.085,z),.12,dk); n+=1
    tube([(.62,0,1.0),(.62,0,1.62)],[.10,.075],mat('an',(.05,.07,.12),.5),sub=1); arms((.09,.13,.22),'hip',.82,-.45,.06); return F
def yogurt(pose):
    f=dict(cx=0,ez=.22,ex=.31,re=.27,mz=-.38,mw=.28,lip=.03,iris=(.45,.10,.22),bw=.045)
    def fn(p,t): z=-1.4+2.25*t; r=(.74+.30*t)*max(0,1-abs(2*t-1)**16)**.2; return np.c_[r*np.cos(p),r*.95*np.sin(p),np.full_like(p,z)]
    v,fc=lathe(fn,260,240); z=v[:,2]; col=np.tile(np.array([.90,.88,.86]),(len(v),1)); a=np.arctan2(v[:,1],v[:,0])
    k=np.clip((-.72+.06*np.sin(a*7)-z)/.015,0,1)[:,None]; col=col*(1-k)+np.array([.85,.16,.34])*k
    blushcol(col,v,f,0,(.95,.42,.52),.6); m=mat('yg',(1,1,1),.28,sss=.25,sr=(1,.7,.7),attr='col',coat=.4); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.86,.80,.80),.3,sss=.2),mat('lid',(.90,.45,.58),.3,sss=.2),mat('lip',(.70,.18,.30),.3,coat=.5),(.25,.07,.12))
    ell((0,F.y(0,-.05)-.03,-.05),(.08,.08,.07),F.mskin2); fo=mat('foil',(.80,.80,.84),.22,metal=1)
    vv,ff=lathe(lambda p,t:np.c_[(1.13+.018*np.cos(p*34))*np.cos(p)*(0<t<1),(1.07+.018*np.cos(p*34))*np.sin(p)*(0<t<1),np.full_like(p,.85+.05*t)],240,10); mesh('foil',vv,ff,fo)
    vv=[];ff=[]
    for i in range(24):
        t=i/23; 
        for j in range(12): q=j/11-.5; vv.append((-.60-.55*math.sin(t*2.0)*.75+q*.25,-.30+q*.95*(1-.45*t),.93+.62*t*math.sin(t*2.1)))
    for i in range(23):
        for j in range(11): k=i*12+j; ff.append((k,k+1,k+13,k+12))
    o=mesh('tab',vv,ff,fo); o.modifiers.new('s','SOLIDIFY').thickness=.015
    w=mat('wt',(1,.95,.9),.5); y=F.y(0,-.98); txt('CADUCA',(0,y-.02,-.90),.19,w,(82,0,0)); txt('MAÑANA',(0,y-.0,-1.12),.19,w,(82,0,0))
    arms((.88,.80,.80),'up',.88,-.3,.055); return F
def tupper(pose):
    f=dict(cx=0,ez=.12,ex=.40,re=.25,mz=-.42,mw=.40,lip=.026,iris=(.55,.75,.05),bw=.06)
    v,fc=lathe(sbox(1.25,.85,-1.25,.68,5,12,.05),360,240); col=np.tile(np.array([.34,.42,.33]),(len(v),1)); rg=np.random.default_rng(5)
    for i in range(60):
        c=np.array([rg.uniform(-1.2,1.2),-.85,rg.uniform(-1.2,.0)-.1]); r=rg.uniform(.06,.24); d=np.hypot(v[:,0]-c[0],(v[:,2]-c[2])*1.2); k=(np.clip(1.5-d/r,0,1)*(v[:,1]<0)*.8)[:,None]; col=col*(1-k)+np.array([(.10,.26,.05),(.45,.10,.03),(.03,.10,.05),(.50,.52,.38)][i%4])*k
    m=mat('tp',(1,1,1),.32,sss=.3,sr=(.4,1,.4),attr='col',coat=.7); b=mesh('body',v,fc,m,cols=col); F=Face(b,f)
    commons(F,m,mat('l2',(.24,.31,.22),.4,sss=.2),mat('lid',(.14,.20,.12),.4,sss=.2),mat('lip',(.05,.09,.04),.4),(.04,.07,.02))
    ld=mat('lidb',(.05,.20,.38),.3,sss=.1,coat=.3); vv,ff=lathe(sbox(1.40,1.0,.66,.92,5,6),260,60); o=mesh('lid0',vv,ff,ld); o.rotation_euler=(0,D(-5),0); o.location=(0,0,.05)
    gm=[mat('mo%d'%i,c,.95,sheen=.6,bump=1) for i,c in enumerate(((.16,.36,.10),(.62,.68,.55),(.05,.16,.10)))]
    for i in range(46): x=rg.uniform(-1.2,1.25); s_=rg.uniform(.05,.15)*(1.2 if x>0 else .7); ell((x,-.86-rg.uniform(0,.1),.66+rg.uniform(-.06,.08)+.05*x),(s_,s_*.8,s_*.8),gm[i%3],n=14)
    for x,l in((-.8,.35),(.35,.55),(.75,.75),(1.0,.4)): tube([(x,-.92,.62),(x+.02,-.97,.62-l*.6),(x-.01,-.96,.62-l)],[.05,.04,.065],mat('sl',(.22,.50,.06),.1,sss=.4,coat=1))
    return F
S3={'sock':(lambda:sock(''),e(lid=56,brow=(.11,-.07,.02),roll=10),ms(-.08),{'R':(.8,0)}),
 'washer':(lambda:washer(''),e(lid=4,brow=(-.02,-.02,-.07)),ms(-.05),{'L':(-.8,0)}),
 'phone':(lambda:phone(''),e(lid=66,low=60,brow=(.12,-.08,.04),pupil=.75),ms(-.05),{'R':(.8,0)}),
 'oldphone':(lambda:oldphone(''),e(lid=18,brow=(.03,.0,-.02),roll=5),ms(.0),{'L':(-.8,0)}),
 'yogurt':(lambda:yogurt(''),e(lid=66,low=60,brow=(.13,-.09,.04),roll=8,pupil=.75),ms(-.07),{'R':(.8,.2)}),
 'tupper':(lambda:tupper(''),e(lid=14,brow=(-.10,.06,-.04),roll=-12,pupil=.55),ms(.10),{'L':(-.8,0)})}
if __name__=='__main__':
    src=open('/home/claude/s/chars2.py').read(); S2=eval('{'+src.split("S2={")[1].split("\n}\n")[0]+'}')
    S2.update(S3); _a=_b
    exec(src.split("if __name__=='__main__':")[1].replace('\n    ','\n'))
