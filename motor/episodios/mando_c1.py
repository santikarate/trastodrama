import json
SO=dict(fondo='sofa',bz=1.12,by=.47,blur=9,encimera=1450,color_encimera=[52,46,112]); SA=dict(fondo='salon',bz=1.25,by=.46,bx=.42,blur=6,encimera=1450,color_encimera=[52,78,128])
def esc(B,act,lin,**k): d=dict(B,antes=.1,despues=.12); d.update(actores=act,lineas=[dict(quien=q,texto=t,**x) for q,t,x in lin]); d.update(k); return d
def sol(i,**k): d=dict(id=i,x=540,y=985,escala=.9,suelo=1590,delante=True); d.update(k); return d
def iz(i,**k): d=dict(id=i,x=285,y=1010,escala=.72,suelo=1530,delante=True,mira='der'); d.update(k); return d
def pes(**k): d=dict(id='peseta',x=775,y=1120,escala=.7,suelo=1500,mira='izq'); d.update(k); return d
def tel(**k): d=dict(id='tele',x=540,escala=.66,suelo=1490,delante=True); d.update(k); d['y']=int(1478-673*d['escala']); return d
import random; R=random.Random(4)
def lluvia(n,t0=.0,dt=.09):
    o=[]
    for i in range(n):
        x=90+((i*397)%900); y=1500+(i*53)%260; t=t0+i*dt; g=R.randint(-70,70); s=.26+.03*(i%3)
        o.append(dict(id='aguacate',x=x,y=y,escala=s,mueve=[[0,x,-500],[t,x,-500],[t+.38,x,y],[t+.47,x,y-45],[t+.56,x,y]],giro=[[0,g-160],[t,g-160],[t+.38,g]]))
    return sorted(o,key=lambda a:a['y'])
def pila(n): 
    o=[dict(id='aguacate',x=90+((i*397)%900),y=1560+(i*53)%230,escala=.26+.03*(i%3),giro=[[0,(i*67)%140-70],[9,(i*67)%140-70]]) for i in range(n)]
    return sorted(o,key=lambda a:a['y'])
def mano(*ts,x=890,y=520):   # palmada en cada instante
    m=[[0,1700,y]]
    for t in ts: m+=[[t-.16,1700,y],[t,x,y],[t+.09,x,y],[t+.34,1700,y]]
    return dict(id='mano',x=1700,y=y,escala=.9,mueve=m)
def tumbo(*ts): 
    g=[[0,0]]
    for t in ts: g+=[[t-.02,0],[t+.06,-17],[t+.2,7],[t+.38,0]]
    return g
V='mano';P='peseta';T='tele'
E=dict(serie='El mando',titulo='Capítulo 1: El sofá',gancho='No pienso salir',escenas=[
 esc(SO,[sol('mando_s',tiembla=3,pose='nervios')],[(V,'¡¿Quién ha cogido el mando?!',dict(vel=1.2)),('mando_s','No pienso salir.',dict(vel=.85,espera=.35))],titulo=True,musica='tension',camara='golpe',sacude=22,efectos=[['patada',0]],antes=.15,despues=.3),
 esc(SA,[sol('mando',giro=tumbo(1.75)),mano(1.75)],[('mando','Si no tengo pilas, me pegan.',dict(vel=1.12))],musica='comica',efectos=[['barrido',1.55],['toc',1.75],['golpe',1.75]],min=2.4),
 esc(SA,[sol('mando_d',giro=tumbo(1.5)),mano(1.5)],[('mando_d','Y si tengo pilas...',dict(vel=1.0)),('mando_d','también.',dict(vel=.85,espera=.85))],efectos=[['barrido',1.3],['toc',1.5],['golpe',1.5]],despues=.45),
 esc(SO,[iz('mando',hasta=1.35,ojos='lado'),iz('mando_s',entra=1.35,salta=1.35,pose='susto'),pes(mueve=[[0,775,2100],[.45,775,1060],[.6,775,1120]])],[(P,'¿Tú eres nuevo?',dict(vel=1.0,espera=.4)),('mando_s','¡¿Y tú quién eres?!',dict(vel=1.25,espera=.15))],musica='misterio',efectos=[['plof',.4]]),
 esc(SO,[sol(P,y=1020,suelo=1508,pose='jarra')],[(P,'La peseta. Me caí en el noventa y ocho.',dict(vel=1.05,sub='La peseta. Me caí en el 98.')),(P,'¿Qué tal lo del euro?',dict(vel=.95,espera=.4))],musica='comica',camara='golpe',efectos=[['golpe_alto',0]],antes=.3,despues=.2),
 esc(SO,[sol('mando_d',ojos='lado')],[('mando_d','Bien... bien.',dict(vel=.8,espera=.9))],despues=.4,efectos=[['boton',.4]]),
 esc(SO,[iz('mando'),pes(pose='pregunta')],[(P,'Pues ahí dentro hay otro como tú.',dict(vel=1.0)),('mando','¿Otro mando?',dict(vel=1.1,espera=.2))],musica='misterio',despues=.15),
 esc(SO,[sol('mando_v',luz=.24,pose='reposo',mueve=[[0,540,1090,.62],[2.2,540,985,.9]],suelo=1590)],[('mando_v','Hijo...',dict(vel=.8,espera=.7))],ambiente=.5,musica='misterio',efectos=[['trueno',.05],['toc',.5],['toc',1.0]],despues=.45),
 esc(SO,[sol('mando_s',pose='cara',tiembla=3,escala=1.02,y=1070)],[('mando_s','¡¿Papá?!',dict(vel=.9,espera=.15))],camara='golpe',efectos=[['golpe_mas',0]],despues=.5),
 esc(SO,[sol('mando_v',pose='abre')],[('mando_v','Cuánto has crecido.',dict(vel=.88)),('mando_v','Ya tienes hasta botón rojo.',dict(vel=1.05,espera=.3))],musica='triste',despues=.3),
 esc(SO,[iz('mando_s',x=270,pose='abre'),iz('mando_v',x=800,mira='izq',delante=False)],[('mando_s','¡Mamá dijo que te fuiste a por pilas!',dict(vel=1.2))],musica='comica',despues=.45),
 esc(SO,[sol('mando_v',pose='jarra')],[('mando_v','Yo no me fui.',dict(vel=.92)),('mando_v','A mí me escondieron.',dict(vel=.85,espera=.45))],musica='tension',efectos=[['golpe',1.45]],despues=.4),
 esc(SO,[sol('mando_s',pose='susto')],[('mando_s','¿Quién?',dict(vel=1.0,espera=.1))],musica='tension',camara='golpe',despues=.6),
 esc(SO,[sol(P,y=1020,suelo=1508,pose='nervios',ojos='lado',tiembla=2)],[(P,'Uy... qué tarde es.',dict(vel=.95,espera=.75))],camara='golpe',efectos=[['golpe_mas',.05]],despues=.7),
],cartela=dict(etiquetas=['A: LA PESETA','B: LA FAMILIA'],pregunta='¿Quién escondió a papá?',actores=[dict(id='peseta',fondo='sofa',pose='nervios',escala=.6),dict(id='mando_v',fondo='sofa',pose='jarra',escala=.54)]))
for e in E['escenas']: e['efectos']=[x for x in e.get('efectos',[]) if not x[0].endswith('_no')]
json.dump(E,open('/tmp/trastodrama/motor/episodios/mando_01.json','w'),ensure_ascii=False,indent=1)
