# Decorado 'super' (caja de un supermercado) y objeto registradora. uso: python3 super.py super|caja [carpeta]; TX = texto de la pantalla, NOM = nombre
import sys,os,random; which=sys.argv[1]; OUTD=(sys.argv[2:] or ['/tmp'])[0]; AQ=os.path.dirname(os.path.abspath(__file__))
lee=lambda n:open(f'{AQ}/{n}.py').read()
sys.argv=['x']; exec(lee('chars').split("if __name__")[0]); exec("def sbox"+lee('chars3').split("def sbox")[1].split("def front")[0])
if which=='super':
    b=lee('bg').split("which=os.environ")[0]; exec(b.split('\n',1)[1])
    b=lee('bg2').split("random.seed(3)")[1].split("s=base(")[0]; exec(b); random.seed(3)
    s=base((0,-11.5,.6),(0,2,1.05),62,14,1.4); pal=[(.75,.08,.06),(.95,.55,.08),(.10,.40,.55),(.85,.82,.72),(.15,.45,.18),(.55,.12,.45)]
    shell((.52,.62,.50),(.55,.50,.42)); wh=mat('wh',(.86,.88,.90),.35,coat=.4); wd=mat('wd',(.50,.28,.12),.6)
    for z in(-.35,.95,2.25):   # estanterias llenas
        box3((0,5.6,z),(8.4,1.1,.10),wh); box3((0,5.02,z),(8.4,.05,.20),mat('pr',(.85,.10,.08),.4,coat=.4),.01)
        for i in range(7): box3((-3.1+i*1.04,4.98,z),(.42,.03,.15),mat('et',(.97,.95,.85),.7),.005)
        for i in range(13):
            x=-3.7+i*.62; k=(i*3+int(z*2)+2)%4; c=mat('it',pal[(i*5+int(z*3))%6],.25,coat=.6)
            if k==0: bottle(x,5.4,z+.05,1.0,.20,c,wh)
            elif k==1: cyl(x,5.4,z+.05,z+.70,.24,c); cyl(x,5.4,z+.70,z+.78,.25,mat('lc',(.9,.75,.3),.3,metal=1))
            elif k==2: box3((x,5.4,z+.48),(.46,.4,.84),c,.03); box3((x,5.19,z+.45),(.30,.02,.34),wh,.01)
            else: cyl(x,5.4,z+.05,z+.46,.23,c); cyl(x,5.4,z+.48,z+.88,.23,c)
    for x,c in((-2.2,(.92,.62,.06)),(0,(.62,.05,.05)),(2.2,(.90,.35,.04))):   # cajones de fruta
        box3((x,4.3,-1.25),(1.9,1.0,.62),wd,.04)
        for i in range(5):
            for j in range(2): ell((x-.72+i*.36,4.05+j*.35,-.86+.07*j),(.20,.20,.20),mat('fr',c,.35,coat=.4))
    box3((0,4.6,4.25),(4.7,.14,.95),mat('ca',(.75,.05,.05),.35,coat=.6),.08); txt('DEVOLUCIONES',(0,4.50,4.25),.56,mat('tx',(1,1,1),emit=1.2))
    for x in(-1.9,1.9): tube([(x,4.6,4.7),(x,4.6,8)],.025,mat('ch',(.6,.62,.65),.2,metal=1),sub=1)
    L((-3,-4,7),4,560,(1,.95,.86),(0,5,1)); L((4,-2,5),3,260,(.85,.95,1),(0,5,0)); L((0,3,6),3,260,(1,.97,.9),(0,5,2))
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.35; s.cycles.samples=28; s.render.resolution_percentage=int(os.environ.get('RP','60')); render(s,f'{OUTD}/super.png')
else:
    W,H=1620,2160; s=reset(); s.cycles.samples=28; s.render.resolution_percentage=int(os.environ.get('RP','100'))
    exec('def box3'+lee('bg').split('def box3')[1].split('def archpts')[0])
    g=mat('g',(.80,.83,.86),.3,coat=.6); d=mat('d',(.05,.07,.10),.25,coat=.8); r=mat('r',(.75,.06,.05),.3,coat=.6)
    box3((0,0,-.95),(2.3,1.3,.55),r,.10); box3((0,-.62,-.95),(.7,.10,.10),g,.03); box3((0,.05,-.45),(2.1,1.1,.5),g,.10)
    for i in range(5):
        for j in range(2): box3((-.7+i*.35,-.54,-.36-j*.20),(.25,.10,.14),mat('k',[(.95,.95,.92),(.98,.70,.12)][(i==4)*1],.4),.03)
    box3((-.45,.25,.10),(.2,.2,.8),g,.04); box3((-.1,.15,.72),(1.9,.24,.95),g,.09); box3((-.1,.02,.72),(1.65,.04,.72),d,.03)
    txt(os.environ.get('TX','0,25'),(-.1,-.02,.72),.34,mat('tx',(.25,1,.45),emit=3))
    render(s,f'{OUTD}/{os.environ.get("NOM","caja")}_X.png')
