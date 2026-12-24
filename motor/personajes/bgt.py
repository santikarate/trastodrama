src=open('/home/claude/s/bg2.py').read(); exec(src.split("if which=='cellar':")[0])
s.camera.location=(0,-9,.6); s.camera.rotation_euler=(D(90),0,0); s.camera.data.lens=30; s.camera.data.dof.focus_distance=11; s.camera.data.dof.aperture_fstop=3
mt=mat('dr',(.20,.27,.36),.42,metal=.25,coat=.3); v,f=lathe(lambda p,t:np.c_[4.2*np.cos(p),np.full_like(p,-10+16*t),.6+4.2*np.sin(p)],120,60)
n=120; keep=[q for q in f if len(q)==4]; mesh('tun',v,keep,mt)
v2,f2=lathe(lambda p,t:np.c_[4.2*t*np.cos(p),np.full_like(p,6.),.6+4.2*t*np.sin(p)],120,20); mesh('fon',v2,f2,mat('fo',(.17,.24,.33),.45,metal=.2,coat=.2))
hl=mat('ho',(.01,.012,.018),.8)
for r in range(14):
    for k in range(26): a=2*math.pi*(k+.5*(r%2))/26; ell((4.17*math.cos(a),-6+r*.85,.6+4.17*math.sin(a)),(.10,.10,.10),hl,n=10)
for q in range(3): a=q*2*math.pi/3+math.pi/6; box3((3.75*math.cos(a),-1,.6+3.75*math.sin(a)),(.5,13,.5),mt,.12)
for r in range(1,4):
    for k in range(r*9): a=2*math.pi*k/(r*9); 
    [ell((( .9+r*.8)*math.cos(2*math.pi*k/(r*9)),5.96,.6+(.9+r*.8)*math.sin(2*math.pi*k/(r*9))),(.09,.05,.09),hl,n=10) for k in range(r*9) if not(abs((.9+r*.8)*math.cos(2*math.pi*k/(r*9)))<1.1 and (.9+r*.8)*math.sin(2*math.pi*k/(r*9))<1.6)]
# puertecita de madera con luz
archfill(0,-1.75,.55,.82,5.93,mat('luz',(1,.62,.22),emit=7)); wd2=mat('wd',(.34,.14,.05),.5,coat=.2); p=archpts(0,-1.75,.55,.70)
o=mesh('pu',[(x,5.86,z) for x,z in p],[tuple(range(len(p)))],wd2,smooth=False); o.modifiers.new('s','SOLIDIFY').thickness=.1
for x in(-.35,0,.35): box3((x,5.79,-.55),(.03,.04,2.3),mat('ln',(.12,.05,.02),.7),.005)
for z in(-1.3,.2): box3((0,5.77,z),(1.3,.05,.12),mat('hi',(.12,.10,.09),.4,metal=.8),.01)
ell((.48,5.70,-.55),(.09,.09,.09),mat('gd',(.95,.62,.2),.2,metal=1))
L((0,5.3,-.4),1.2,90,(1,.6,.25),(0,-4,-3)); L((0,-3,3.6),2.5,170,(.50,.62,1),(0,6,.4)); L((-2.6,2,2.8),1.5,90,(.6,.5,1),(1,6,0)); L((2.4,-4,3),2,60,(1,.75,.55),(0,2,-3))
s.world.node_tree.nodes['Background'].inputs[1].default_value=.22; s.cycles.samples=34; s.render.resolution_percentage=58; render(s,'/home/claude/v/bg/tambor.png')
