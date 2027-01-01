# genera herencia_01.json:  python3 herencia.py
import json,os
OF=dict(fondo='office',bx=.5,bz=1.1,by=.47,blur=8,encimera=1500,color_encimera=[34,48,88]); JA=dict(fondo='jardin',bx=.5,bz=1.05,by=.48,blur=4)
S=[]
def a(id,x,y=1150,e=.62,**k): return dict(id=id,x=x,y=y,escala=e,**k)
def l(q,t,v=1,e=0,**k): return dict(quien=q,texto=t,vel=v,**({'espera':e} if e else {}),**k)
def esc(F,ac,li,an=.1,de=.2,mu='comica',ef=(),**k): S.append(dict(F,antes=an,despues=de,actores=ac,lineas=li,musica=mu,efectos=[list(x) for x in ef],**k))
esc(OF,[a('pine',540,820,.62,pose='abre'),a('kiwi_s',190,1310,.38,mira='der',pose='reposo',salta=1.9),a('uva_s',540,1330,.38,pose='reposo'),a('sandia_s',890,1310,.38,mira='izq',pose='reposo')],[l('pine','Le dejo la casa a mi único hijo.',1.05),l('kiwi_s','¡Si somos tres!',1.2,.2)],mu='tension',ef=[('golpe',0)],titulo=True,camara='acerca')
esc(OF,[a('pera_n',540,1130,.76,pose='nervios')],[l('pera_n','Ay... qué calor hace aquí.',.95,.35)],de=.35,ef=[('glup',.1)])
esc(OF,[a('kiwi',265,1170,.54,mira='der',pose='mano_pecho'),a('pera',800,1130,.56,mira='izq',pose='reposo')],[l('kiwi','Mamá. ¿Quién es mi padre?',1.0),l('pera','El jardinero.',.9,.5)],mu='tension',ef=[('golpe',2.5)])
esc(JA,[a('perajoven',265,1160,.54,mira='der',pose='mano_pecho'),a('jardinero',800,1200,.54,mira='izq',pose='mano_pecho',mueve=[[0,800,2100],[.35,800,1120],[.5,800,1190]])],[l('jardinero','Señora... su marido se ha ido.',.95,.3),l('perajoven','Por fin.',.85,.3)],mu='boda',ef=[('plof',.1),('magia',.4)],de=.35,rotulo='HACE 30 AÑOS',rotulo_t=84,rotulo_y=330)
esc(OF,[a('uva',265,1170,.55,mira='der',pose='mano_pecho'),a('pera',800,1130,.56,mira='izq',pose='jarra')],[l('uva','¿Y el mío?',1.05),l('pera','El padrino de la boda.',.95,.25),l('uva','¿De qué boda?',1.05,.15),l('pera','De la mía.',.85,.45)],ef=[('golpe',4.6)],de=.35)
esc(OF,[a('sandia',540,1130,.78,pose='mano_pecho',gestos=[[1.6,'arriba']])],[l('sandia','Pues la casa es mía.',1.05),l('sandia','Yo soy clavadito a papá.',.95,.2)],mu='boda',de=.1)
esc(OF,[a('papa',540,1120,.80,pose='jarra',mueve=[[0,1700,1120],[.22,500,1120],[.34,540,1120]])],[l('papa','Quería ver quién lloraba.',.95,.7),l('papa','Nadie.',.8,.6)],mu='tension',ef=[('portazo',0),('trueno',.15)],an=.1,de=.4,camara='golpe',sacude=14,flash=True)
esc(OF,[a('kiwi_s',195,1200,.43,mira='der',pose='reposo',tiembla=2),a('sandia_s',885,1200,.43,mira='izq',pose='reposo',tiembla=2),a('uva_s',540,1180,.46,pose='reposo',tiembla=2)],[l('uva_s','Papá... ¿y a quién hemos enterrado?',.95,.2)],mu='tension',de=.3,camara='acerca')
esc(OF,[a('pera_n',275,1130,.56,mira='der',pose='mano_pecho'),a('papa',800,1160,.56,mira='izq',pose='jarra')],[l('pera_n','Un momento. ¿Y el jardinero?',1.05,.1)],mu='tension',de=.2)
esc(OF,[a('papa',540,1130,.80,pose='jarra'),a('sombrero',540,700,.80,mueve=[[0,540,-500],[.3,540,-500],[.55,540,720],[.65,540,690]])],[l('papa','De vacaciones.',.78,.9)],mu='tension',ef=[('golpe',.45)],de=.5,camara='acerca')
E=dict(serie='La herencia',titulo='Capítulo 1: El testamento',gancho='¿Quién es el hijo?',escenas=S,cartela=dict(pregunta='¿A quién han enterrado?',etiquetas=['A: AL JARDINERO','B: AL PADRINO'],actores=[dict(id='jardinero',fondo='jardin',pose='abre',escala=.56),dict(id='papa',fondo='office',pose='jarra',escala=.56)],dura=2))
json.dump(E,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'herencia_01.json'),'w'),ensure_ascii=False,indent=1)
