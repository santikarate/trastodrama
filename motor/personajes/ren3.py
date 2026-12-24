import sys; src=open('/home/claude/e2/ren.py').read(); sys.argv=['x']; exec(src.split("HD={")[0].replace("_g=sys.argv[1:]","_g=[]"))
def base():
    v,fc=lathe(sbox(1.05,.85,-1.75,.10,4.5,9,-.10),360,240); mesh('body',v,fc,mat('bl',(.42,.012,.02),.18,coat=1))
    ch=mat('chr',(.75,.77,.80),.12,metal=1); y=-.80
    bk=mat('pn',(.03,.03,.035),.25,coat=.6); v,f=lathe(sbox(.62,.08,-1.35,-.55,5,9),160,80); o=mesh('pan',v,f,bk); o.location=(0,-.86,0)
    v,f=lathe(lambda p,t:np.c_[.24*np.cos(p)*(0<t<1),np.full_like(p,-.10*t),.24*np.sin(p)*(0<t<1)],60,14); o=mesh('btn',v,f,mat('on',(1,.35,.02),.25,emit=1.2,coat=.5)); o.location=(0,-.93,-.95)
    tube([(.80*math.cos(a),.68*math.sin(a),.14) for a in np.linspace(0,6.283,72,endpoint=False)],.09,ch,closed=True)
    for q in range(4): a=q*math.pi/2+.5; tube([(0,0,.22),(.22*math.cos(a),.2*math.sin(a),.30),(.36*math.cos(a),.32*math.sin(a),.42)],[.05,.035,.01],ch)
    gl=mat('glass',(.80,.92,1),.03,coat=1,alpha=.17); vv,ff=lathe(lambda p,t:np.c_[(.68+.26*t)*np.cos(p)*(0<t<1),(.60+.22*t)*np.sin(p)*(0<t<1),np.full_like(p,.16+1.42*t)],140,70); mesh('jar',vv,ff,gl)
    tube([(.94*math.cos(a),.82*math.sin(a),1.58) for a in np.linspace(0,6.283,72,endpoint=False)],.03,mat('rim',(.9,.97,1),.05,coat=1,alpha=.6),closed=True)
    for i in range(5): z=.45+i*.22; tube([(-.30,-(.60+.22*(z-.16)/1.42)*.95,z),(-.12,-(.60+.22*(z-.16)/1.42)-.0,z)],.012,mat('mk',(1,1,1),emit=.5),sub=1)
    k=mat('bk',(.015,.015,.02),.3,coat=.4); tube([(.86,0,1.35),(1.25,0,1.25),(1.27,0,.6),(.78,0,.40)],.085,k)
def tapa():
    bk=mat('bk',(.03,.03,.035),.3,coat=.5); vv,ff=lathe(lambda p,t:np.c_[.98*np.cos(p)*(0<t<1),.86*np.sin(p)*(0<t<1),np.full_like(p,1.56+.16*t)],100,20); mesh('ld',vv,ff,bk); ell((0,0,1.78),(.26,.24,.13),bk)
for n,f in(('bat',base),('tapa',tapa)):
    s=reset(); s.cycles.samples=40; f(); render(s,OUT+n+'_X.png'); json.dump(dict(bm=[0,0,0,0],be=[0,0,0,0]),open(OUT+n+'.json','w'))
