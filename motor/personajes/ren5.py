# Objetos: bol, cuchara, salero, guinda, eco (monitor), corona. uso: python3 ren5.py nombre...
import sys; src=open('/home/claude/e2/ren.py').read(); _j=sys.argv[1:]; sys.argv=['x']; exec(src.split("HD={")[0].replace("_g=sys.argv[1:]","_g=[]"))
OUT='/home/claude/e5/r/'
def bol():
    ce=mat('ce',(.12,.36,.62),.2,coat=1); wh=mat('wh',(.92,.88,.80),.25,coat=.8); yo=mat('yo',(.96,.92,.88),.22,sss=.3,coat=.6)
    def pr(p,t):   # exterior y vuelta por dentro
        if t<.55: q=t/.55; r=.42+.98*q**.6; z=-.95+1.05*q**1.5
        else: q=(t-.55)/.45; r=1.40-.12*min(1,q*6)-1.0*max(0,q-.17)/.83; z=.10-.55*max(0,q-.17)**1.4
        r*=(0<t<1); return np.c_[r*np.cos(p),r*.85*np.sin(p),np.full_like(p,z)]
    P=[]; v,f=lathe(pr,140,120); P.append(mesh('b',v,f,ce))
    P.append(ell((0,0,-.03),(1.27,1.08,.10),yo,n=90)); P.append(ell((.35,-.25,.05),(.34,.24,.07),yo,n=50)); P.append(ell((-.45,.1,.05),(.40,.26,.06),yo,n=50))
    P.append(tube([(1.36*math.cos(a),1.16*math.sin(a),.11) for a in np.linspace(0,6.283,90,endpoint=False)],.055,wh,closed=True))
    for i in range(14): a=2*math.pi*i/14; P.append(ell((1.17*math.cos(a),.995*math.sin(a),-.30),(.10,.10,.10),wh,n=16))
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH': o.matrix_world=Matrix.Rotation(D(17),4,'X')@o.matrix_world
def cuchara():
    m=mat('mt',(.80,.81,.84),.13,metal=1); ell((0,0,-1.05),(.36,.13,.48),m,n=60); tube([(0,.02,-.65),(0,.0,-.2),(0,-.04,.6),(0,-.02,1.35)],[.07,.055,.06,.10],m); ell((0,-.10,-1.03),(.27,.09,.36),mat('yo',(.96,.90,.86),.22,sss=.3,coat=.6),n=50); ell((.05,-.17,-.95),(.12,.06,.10),mat('t',(.80,.10,.05),.3,sss=.2),n=30)
def cuchara_l():
    m=mat('mt',(.80,.81,.84),.13,metal=1); ell((0,0,-1.05),(.36,.13,.48),m,n=60); tube([(0,.02,-.65),(0,.0,-.2),(0,-.04,.6),(0,-.02,1.35)],[.07,.055,.06,.10],m)
def salero():
    gl=mat('g',(.80,.90,.97),.05,coat=1,alpha=.35); v,f=lathe(sbox(.50,.44,-1.1,.55,3.2,9,-.08),160,120); mesh('g',v,f,gl); v,f=lathe(sbox(.42,.37,-1.03,.18,3.2,9,-.06),120,80); mesh('s',v,f,mat('s',(.97,.97,.95),.9))
    mt=mat('m',(.78,.79,.82),.16,metal=1); v,f=lathe(lambda p,t:np.c_[.49*np.cos(p)*(1-t**5)**.5*(0<t<1),.45*np.sin(p)*(1-t**5)**.5*(0<t<1),np.full_like(p,.50+.50*t)],100,60); mesh('c',v,f,mt)
    for x,y in((0,0),(.15,.1),(-.15,.1),(.15,-.12),(-.15,-.12)): ell((x,y,.985),(.035,.035,.03),mat('h',(.02,.02,.02),.8),n=12)
    v,f=lathe(sbox(.36,.03,-.30,.12,5,9),80,40); o=mesh('l',v,f,mat('e',(.75,.10,.08),.4)); o.location=(0,-.44,-.35); txt('SAL',(0,-.49,-.44),.30,mat('w',(1,1,1),emit=.6))
def guinda():
    r=mat('r',(.72,.015,.03),.10,sss=.25,coat=1); v,f=lathe(lambda p,t:np.c_[.62*max(0,1-abs(2*t-1)**2.2)**(1/2.2)*np.cos(p),.60*max(0,1-abs(2*t-1)**2.2)**(1/2.2)*np.sin(p),np.full_like(p,-.62+1.12*t-(.16*math.exp(-(max(0,1-abs(2*t-1)**2.2)**(1/2.2)*.62/.28)**2) if t>.5 else 0))],140,120); mesh('g',v,f,r); tube([(0,0,.36),(.05,0,.75),(.22,0,1.1),(.46,0,1.32)],[.045,.035,.035,.06],mat('t',(.22,.30,.06),.5))
def eco():
    p=mat('p',(.80,.84,.86),.3,coat=.5); v,f=lathe(sbox(1.45,.28,-.75,1.45,9,16),260,180); mesh('b',v,f,p); v,f=lathe(sbox(1.24,.05,-.50,1.25,12,20),200,140); o=mesh('s',v,f,mat('sc',(.008,.02,.035),.15,coat=.4)); o.location=(0,-.27,0)
    tube([(0,0,-.7),(0,0,-1.35)],.13,p); v,f=lathe(lambda q,t:np.c_[.75*np.cos(q)*(0<t<1),.45*np.sin(q)*(0<t<1),np.full_like(q,-1.45+.14*t)],100,20); mesh('ba',v,f,p); ell((1.1,-.33,-.63),(.06,.04,.06),mat('v',(.15,1,.35),emit=6),n=16); ell((.9,-.33,-.63),(.06,.04,.06),mat('n',(1,.4,.05),emit=3),n=16)
def corona():
    g=mat('g',(.98,.66,.12),.16,metal=1); c=-.02
    tube([(c+.80*math.cos(a),.70*math.sin(a),1.24) for a in np.linspace(0,6.283,90,endpoint=False)],.07,g,closed=True)
    n=9
    for i in range(n):
        a=2*math.pi*(i+.25)/n; x,y=c+.80*math.cos(a),.70*math.sin(a); w=.24; q=(-math.sin(a),math.cos(a)); vv=[(x-q[0]*w,y-q[1]*w,1.24),(x+q[0]*w,y+q[1]*w,1.24),(c+(x-c)*1.10,y*1.10,1.78)]; o=mesh('p',vv,[(0,1,2)],g,smooth=False); o.modifiers.new('s','SOLIDIFY').thickness=.06; ell((c+(x-c)*1.10,y*1.10,1.80),(.075,)*3,mat('b',[(.85,.05,.08),(.10,.45,.85),(.10,.65,.25)][i%3],.1,coat=1),n=24)
for n in _j:
    s=reset(); s.cycles.samples=32; globals()[n](); render(s,OUT+n+'_X.png'); json.dump(dict(bm=[0]*4,be=[0]*4),open(OUT+n+'.json','w')); print('hecho',n,flush=True)
