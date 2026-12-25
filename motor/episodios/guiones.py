import json
def A(id,x=540,y=1070,e=.86,**k): return dict(id=id,x=x,y=y,escala=e,**k)
def L(q,t,**k): return dict(quien=q,texto=t,**k)
def E(f,ac,li=(),**k): return dict(dict(fondo=f,antes=.25,despues=.2,actores=ac,lineas=list(li)),**k)
def guarda(n,d): json.dump(d,open(f'/home/claude/trastodrama/motor/episodios/{n}.json','w'),ensure_ascii=False,indent=1)
# ------------------------------------------------ EL INFILTRADO 2
ME=dict(encimera=1470,color_encimera=[26,44,84]); T=lambda **k:A('tomato',540,1070,.82,**k); B=lambda **k:A('broccoli',540,1135,.8,**k)
T2=lambda **k:A('tomato',250,1190,.54,mira='der',**k); B2=lambda **k:A('broccoli',820,1130,.60,**dict(dict(mira='izq'),**k))
C=lambda *a,**k:E('cellar',*a,**dict(ME,**k))
BO=(565,1600,.42); TB=dict(encimera=None,tablero=1480,color_tablero=[24,40,76])
guarda('infiltrado_02',dict(serie='El infiltrado',titulo='Capítulo 2: La prueba del postre',gancho='¿Tomate con yogur?',escenas=[
 C([T2(pose='nervios',tiembla=2),B2(gestos=[[.15,'tu_i'],[1.7,'jarra']]),A('bol',*BO,delante=True)],[L('broccoli','Tomás, ha llegado la prueba del postre.')],titulo=True,antes=.1,musica='tension',efectos=[['golpe',0]]),
 C([B(gestos=[[.2,'habla1'],[1.7,'plan']])],[L('broccoli','Si con yogur estás rico, eres una fruta.')],musica='tension'),
 C([T2(pose='nervios'),B2(gestos=[[.15,'habla2'],[1.7,'reposo']],anda=True,mueve=[[1.75,820,1130],[2.75,1420,1130]]),A('bol',*BO,delante=True)],[L('broccoli','Voy a por la cuchara.')],min=2.75,musica='misterio'),
 C([T(gestos=[[.15,'cara'],[1.35,'plan']],ojos='lado')],[L('tomato','Piensa, Tomás... ¡La sal! Nadie pone sal en un postre.')],musica='comica'),
 C([T2(pose='reposo',gestos=[[.15,'tu_d'],[2.75,'reposo']]),A('bol',*BO,delante=True),A('salero',395,1330,.30,mueve=[[.25,395,1330],[.75,565,1080]],giro=[[.6,0],[.95,155],[1.3,140],[1.45,168],[1.65,140],[1.8,168],[2.0,140],[2.15,165]])],[L('tomato','Un poquito. Y otro. Y todo.')],antes=.95,min=3.1,sal=[1.0,3.0,560,1175,1530],camara='quieta',musica='comica'),
 C([B2(anda=True,mueve=[[0,1420,1130],[.8,820,1130]],pose='jarra',gestos=[[.8,'tu_i'],[1.6,'jarra']]),A('bol',*BO,delante=True),T2(pose='nervios',gestos=[[1.55,'arriba']],vuelo=[1.55,.6,565,1350,170,.42],bocas=[[1.5,'W'],[2.3,'E']]),A('bol_d',*BO)],[L('broccoli','¡Al bol!')],antes=.85,min=2.6,efectos=[['vuelo',1.55],['plof',2.1]],musica='accion',camara='quieta',_split=1),
 C([A('bol',540,1370,.72),A('tomato',540,1015,.68,pose='nervios',tiembla=1.5,ojos='lado',bocas=[[1.9,'E']]),A('bol_d',540,1370,.72),A('cuchara_l',900,300,.72,mueve=[[1.5,900,250],[2.05,880,1010],[2.35,840,1060],[2.8,980,300],[3.1,1100,-300]],giro=[[1.5,18],[2.05,20],[2.35,45],[2.8,60]],hasta=2.3),A('cuchara',900,300,.72,mueve=[[1.5,900,250],[2.05,880,1010],[2.35,840,1060],[2.8,980,300],[3.1,1100,-300]],giro=[[1.5,18],[2.05,20],[2.35,45],[2.8,60]],entra=2.3)],[L('tomato','Qué fresquito está esto...')],min=3.0,**TB,musica='misterio',efectos=[['barrido',2.3]],camara='quieta'),
 C([B(pose='reposo',gestos=[[.1,'pregunta']],ojos='lado',bocas=[[.35,'O'],[.95,'X'],[1.25,'E'],[1.5,'X'],[1.75,'E'],[2.0,'X']]),A('cuchara',1000,900,.62,mueve=[[0,1250,1250],[.5,835,1325],[1.0,835,1325],[1.4,1400,1250]],giro=[[0,95],[.5,100]])],min=2.7,efectos=[['glup',1.0]],musica='misterio'),
 C([B(gestos=[[.1,'susto'],[1.2,'abre']])],[L('broccoli','¡Está salado! ¡Esto no es un postre!')],camara='golpe',sacude=8,efectos=[['golpe_alto',0]],musica='comica'),
 C([A('bol',540,1370,.72),A('tomato',540,1015,.68,pose='arriba',salta=.25),A('bol_d',540,1370,.72)],[L('tomato','¡Entonces soy verdura!')],**TB,musica='comica',efectos=[['magia',.1]]),
 C([A('bol',540,1370,.72),A('tomato',540,1015,.68,pose='plan',ojos='lado'),A('bol_d',540,1370,.72)],[L('tomato','Oiga, jefe. ¿Y usted cómo sabe a qué sabe un postre?')],**TB,musica='misterio',antes=.35),
 C([B(pose='nervios',tiembla=2.5),A('guinda',700,650,.2,mueve=[[.7,700,650],[1.05,790,1560],[1.2,820,1440],[1.36,850,1560],[1.46,865,1510],[1.56,880,1560]],giro=[[.7,0],[1.6,300],[1.9,365]],entra=.7,delante=True)],[L('broccoli','Me lo han contado.',vel=1.05)],antes=1.95,min=3.3,efectos=[['suspiro',0],['toc',1.02]],musica='misterio'),
 C([A('tomato',540,1070,.82,pose='tu_d',gestos=[[1.2,'cara']])],[L('tomato','¿Eso que se le ha caído es una guinda?')],camara='golpe',efectos=[['golpe_mas',0]],musica='tension',despues=.3)],
 cartela=dict(etiquetas=['ES UN GOLOSO','ES UN ESPÍA'],pregunta='¿Qué esconde el jefe?',actores=[dict(id='broccoli',fondo='cellar',pose='nervios',escala=.6),dict(id='tomato',fondo='cellar',pose='plan',escala=.62)])))
# ------------------------------------------------ EL INFILTRADO 3 (FIN)
GU=(690,1440,.17)
guarda('infiltrado_03',dict(serie='El infiltrado',titulo='Capítulo 3: El secreto del jefe',gancho='¿Qué esconde el jefe?',escenas=[
 C([T2(gestos=[[.15,'tu_d']]),B2(pose='nervios',tiembla=2),A('guinda',565,1555,.22,delante=True)],[L('tomato','Jefe, se le ha caído una guinda de la cabeza.')],titulo=True,antes=.1,musica='tension',efectos=[['golpe',0]]),
 C([B(pose='jarra',ojos='lado',tiembla=1.5)],[L('broccoli','No es una guinda. Es un lunar.')],musica='comica'),
 C([T(gestos=[[.1,'cara'],[1.0,'plan']])],[L('tomato','Pues huele a pistacho.')],musica='comica'),
 C([B(pose='nervios',gestos=[[.5,'mano_pecho']])],[L('broccoli','Está bien. No soy un brócoli.',vel=.85)],antes=.6,despues=.35,musica='triste'),
 C([B(pose='abre')],[L('broccoli','Soy una magdalena de pistacho.')],camara='golpe',sacude=9,efectos=[['golpe_mas',0]],musica='tension',antes=.35,despues=.3),
 C([T(pose='susto')],[L('tomato','¡¿Usted es un postre?!')],camara='golpe',efectos=[['suspiro',0]]),
 C([B(gestos=[[.2,'habla1'],[1.8,'mano_pecho']])],[L('broccoli','Por eso inventé la prueba. Para que nadie sospechara de mí.')],musica='triste'),
 C([T(gestos=[[.3,'mano_pecho'],[2.2,'nervios']],ojos='lado')],[L('tomato','Pues yo también tengo un secreto. Soy fruta.')],musica='comica',antes=.4),
 C([B(pose='jarra')],[L('broccoli','Ya lo sé. Vi cómo echabas la sal.')],musica='comica',antes=.45,despues=.35),
 C([T2(gestos=[[.15,'abre'],[1.9,'reposo']]),B2(pose='reposo',gestos=[[2.0,'mano_pecho']])],[L('tomato','¿Y por qué no dijo nada?',pausa=.45),L('broccoli','Porque estaba cansado de esconderme solo.',vel=.85)],musica='triste',despues=.45),
 C([T2(pose='abre'),B2(pose='jarra'),A('guinda',820,600,.2,pegado=['broccoli',10,-715])],[L('tomato','¡Bienvenidos al club! Aquí entra todo el mundo.')],rotulo='Desde aquella noche...',rotulo_t=70,rotulo_y=250,rotulo_dura=2.4,flash=True,antes=1.0,musica='comica',efectos=[['magia',.2]]),
 C([T2(pose='reposo',gestos=[[2.0,'pregunta']]),B2(pose='reposo',gestos=[[.15,'tu_i'],[1.6,'jarra']]),A('guinda',820,600,.2,pegado=['broccoli',10,-715])],[L('broccoli','¿La piña también?',pausa=.45),L('tomato','Depende. ¿Viene con pizza?')],musica='comica',despues=.7)],
 cartela=dict(texto='FIN',etiquetas=['SOY FRUTA','SOY POSTRE'],pregunta='¿Y tú qué escondes?',actores=[dict(id='tomato',fondo='cellar',pose='abre',escala=.62),dict(id='broccoli',fondo='cellar',pose='mano_pecho',escala=.6)])))
# ------------------------------------------------ AMOR MADURO 3
S=lambda **k:A('straw',540,1050,.86,**k); P=lambda **k:A('pine',540,1130,.80,**k)
Q=lambda *a,**k:E('consulta',*a,**k)
guarda('amor_maduro_03',dict(serie='Amor Maduro',titulo='Capítulo 3: La ecografía',gancho='¿Quién es el padre?',escenas=[
 Q([S(pose='barriga',gestos=[[1.3,'mano_pecho']])],[L('straw','Doctora, necesito saber quién es el padre.')],bx=.4,titulo=True,antes=.1,musica='tension',efectos=[['golpe',0]]),
 Q([P(gestos=[[.2,'habla1'],[1.4,'plan']])],[L('pine','Tranquila. Lo veremos en la ecografía.')],bx=.6,musica='comica'),
 Q([S(gestos=[[.2,'plan'],[1.1,'tu_d']])],[L('straw','Un momento. ¿Usted no era el cura?')],bx=.4,musica='comica',antes=.35),
 Q([P(pose='jarra',gestos=[[1.5,'abre']])],[L('pine','Por las mañanas. Por las tardes soy médico.')],bx=.6,musica='comica'),
 Q([A('groom',262,1130,.66,mira='der',gestos=[[.2,'mano_pecho'],[1.7,'jarra']]),A('twin',812,1140,.65,mira='izq',pose='reposo',gestos=[[1.9,'tu_i'],[3.1,'reposo']])],[L('groom','Si sale guapo, es mío.',pausa=.35),L('twin','Somos idénticos.')],bx=.5,musica='comica',despues=.4),
 Q([A('eco',760,1215,.56,hasta=2.35),A('eco_on',760,1215,.56,entra=2.35),A('pine',255,1180,.58,mira='der',gestos=[[.2,'habla1'],[1.75,'senala_d'],[2.6,'abre']],embiste=[2.0,120])],[L('pine','Silencio. Voy a encender la pantalla.')],bx=.5,blur=8,tablero=1470,color_tablero=[205,190,165],min=3.0,camara='quieta',musica='misterio',efectos=[['boton',2.3],['magia',2.4]]),
 Q([A('eco_on',540,1090,.90)],[L('straw','¡Ay! ¡Qué pequeñita es!')],bx=.5,musica='triste'),
 Q([A('eco_on',540,1090,.98)],[L('pine','Un momento. Tiene algo en la cara. Acerco la imagen.')],bx=.5,musica='misterio',despues=.35,efectos=[['boton',3.6]]),
 Q([A('eco_big',540,1090,.96)],[L('pine','Es un bigote.')],bx=.5,camara='golpe',sacude=9,efectos=[['golpe_mas',0]],antes=.9,despues=.45,musica='tension'),
 Q([A('straw',262,1140,.62,mira='der',gestos=[[.1,'susto'],[.8,'tu_d'],[2.2,'jarra']]),A('groom',812,1130,.65,mira='izq',pose='susto',gestos=[[2.3,'cara']])],[L('straw','¡El padre eres tú!',pausa=.3),L('groom','Imposible. Mi bigote era postizo.')],bx=.45,musica='comica'),
 Q([A('twin',550,1090,.86,gestos=[[.2,'abre'],[1.3,'cara']])],[L('twin','A mí no me miréis. Yo llevo parche.')],bx=.6,musica='comica'),
 Q([P(gestos=[[.2,'plan']],ojos='lado')],[L('pine','¿Y quién tiene bigote en esta familia?')],bx=.6,musica='misterio'),
 Q([A('lemon',540,1050,.86,pose='nervios',ojos='lado',gestos=[[.9,'abre'],[2.2,'cara']])],[L('lemon','¿Por qué me miráis todos? ¡Me lo depilé el martes!')],bx=.45,camara='golpe',sacude=7,efectos=[['golpe_alto',0]],antes=.8,despues=.45,musica='comica')],
 cartela=dict(etiquetas=['DE LA SUEGRA','DE OTRO'],pregunta='¿De quién es el bigote?',actores=[dict(id='lemon',fondo='consulta',pose='nervios',escala=.7),dict(id='pine',fondo='consulta',bx=.6,pose='plan',escala=.58)])))
# ------------------------------------------------ CALCETIN 2
R=lambda **k:A('sock',540,1070,.86,**k); V=lambda **k:A('sock_verde',540,1070,.86,**k); K=lambda **k:A('sock_rey',540,1130,.80,**k)
W=lambda *a,**k:E('calcetilandia',*a,**k)
guarda('calcetin_02',dict(serie='El calcetín perdido',titulo='Capítulo 2: La contraseña',gancho='¿Quién llama?',escenas=[
 E('tambor',[A('sock',265,1350,.5,suelo=1660,mira='der',pose='susto',boca='O',salta=.2)],[L('sock','Alguien está llamando a esa puerta.')],blur=2,bz=1.25,by=.56,titulo=True,antes=.75,efectos=[['toc',.02],['golpe',0]],musica='misterio'),
 E('tambor',[R(gestos=[[.2,'nervios'],[1.7,'arriba']],tiembla=2)],[L('sock','Tranquilo, Raya. Eres un calcetín valiente.')],bx=.5,by=.5,bz=1.3,blur=12,musica='comica'),
 E('tambor',[A('sock',265,1350,.5,mira='der',anda=True,mueve=[[0,265,1350,.5],[1.5,400,1230,.27]],pose='reposo',gestos=[[1.5,'tu_d']])],min=2.0,blur=2,bz=1.0,by=.5,camara='acerca',efectos=[['toc',.5]],musica='noche'),
 E('tambor2',[A('sock_verde',545,985,.20,pose='jarra'),A('sock',270,1240,.27,mira='der',pose='mano_pecho',boca='O')],[L('sock_verde','¡Contraseña!')],blur=0,bz=1.35,by=.52,flash=True,camara='acerca',sacude=6,efectos=[['portazo',0]],antes=.7,despues=.2,musica='tension'),
 E('tambor2',[R(pose='nervios',gestos=[[.2,'abre']])],[L('sock','No me la sé.')],bx=.3,by=.4,bz=1.4,blur=14,musica='comica'),
 E('tambor2',[V(pose='jarra',gestos=[[.9,'abre']])],[L('sock_verde','Correcto. No se la sabe nadie.')],bx=.42,by=.52,bz=1.9,blur=16,musica='comica'),
 E('tambor2',[A('sock',262,1130,.62,mira='der',pose='reposo',gestos=[[1.8,'mano_pecho']]),A('sock_verde',812,1130,.62,mira='izq',pose='tu_i',gestos=[[1.6,'reposo'],[4.0,'abre']])],[L('sock_verde','¿Vienes sin pareja?',pausa=.3),L('sock','Sí. He perdido a mi hermano.',pausa=.3),L('sock_verde','Entonces pasa. Este es tu sitio.')],bx=.5,by=.5,bz=1.9,blur=16,musica='triste'),
 W([A('sock',180,1450,.36,suelo=1665,mira='der',desde=-160,tarda=1.0,gestos=[[1.1,'arriba']]),A('sock_verde',880,1450,.36,suelo=1665,mira='izq',pose='abre')],[L('sock','¡Pero si estáis todos!')],rotulo='Calcetilandia',rotulo_y=250,rotulo_dura=2.6,flash=True,blur=0,bz=1.0,by=.5,antes=1.2,despues=.3,musica='boda',efectos=[['magia',.1]]),
 W([V(gestos=[[.2,'habla1'],[1.8,'abre']])],[L('sock_verde','Todos los que la lavadora separó. Aquí nadie necesita pareja.')],bx=.6,musica='comica'),
 W([R(gestos=[[.2,'mano_pecho'],[1.7,'cara']])],[L('sock','Mi hermano se llama Rayo. Es igual que yo.')],bx=.35,musica='triste'),
 W([V(pose='susto',gestos=[[1.2,'senala_d']])],[L('sock_verde','¿Rayo? ¡Rayo es el rey!')],bx=.6,camara='golpe',efectos=[['suspiro',0]],musica='tension'),
 W([K(pose='jarra',gestos=[[.8,'abre']])],[L('sock_rey','Hola, Raya.')],bx=.5,camara='golpe',sacude=8,efectos=[['golpe_alto',0]],antes=.75,despues=.35,musica='boda'),
 W([A('sock',262,1150,.62,mira='der',pose='arriba',gestos=[[2.6,'reposo']]),A('sock_rey',812,1150,.60,mira='izq',pose='reposo',gestos=[[2.8,'nervios']])],[L('sock','¡Hermano! ¡He venido a llevarte a casa!',pausa=.5),L('sock_rey','Es que... no quiero volver.',vel=.88)],bx=.5,musica='triste',despues=.4),
 W([R(pose='susto',boca='O')],bx=.35,camara='golpe',sacude=8,min=1.0,efectos=[['golpe_mas',0]])],
 cartela=dict(etiquetas=['YO VUELVO','YO ME QUEDO'],pregunta='¿Tú volverías?',actores=[dict(id='sock',fondo='calcetilandia',pose='cara',escala=.68),dict(id='sock_rey',fondo='calcetilandia',pose='jarra',escala=.45)])))
# ------------------------------------------------ CALCETIN 3
D2=lambda a,b:[A('sock',262,1150,.62,mira='der',**a),A('sock_rey',812,1150,.60,mira='izq',**b)]
guarda('calcetin_03',dict(serie='El calcetín perdido',titulo='Capítulo 3: El rey Rayo',gancho='¿Por qué no vuelve?',escenas=[
 W([R(pose='susto',gestos=[[.5,'abre']])],[L('sock','¿Cómo que no quieres volver a casa?')],bx=.35,titulo=True,antes=.1,musica='tension',efectos=[['golpe',0]]),
 W([K(gestos=[[.2,'habla1'],[1.5,'abre']])],[L('sock_rey','En casa me pisan. Aquí me aplauden.')],bx=.5,musica='boda'),
 W(D2(dict(pose='mano_pecho',gestos=[[1.6,'reposo']]),dict(pose='jarra',gestos=[[2.0,'plan']])),[L('sock','¡Pero somos una pareja!',pausa=.3),L('sock_rey','Una pareja que huele a pies.')],musica='comica'),
 W([R(gestos=[[.2,'mano_pecho'],[2.0,'nervios']])],[L('sock','Rayo, si vuelvo sin ti... me tirarán a la basura.',vel=.92)],bx=.35,musica='triste',antes=.4,despues=.3),
 W([K(pose='susto')],[L('sock_rey','¡¿A la basura?!')],bx=.5,camara='golpe',efectos=[['suspiro',0]],musica='tension'),
 W([V(pose='jarra',gestos=[[1.3,'plan']])],[L('sock_verde','Es la ley de arriba. Calcetín solo, calcetín fuera.')],bx=.6,musica='triste'),
 W([K(gestos=[[.2,'plan'],[1.4,'tu_i']])],[L('sock_rey','Pues quédate tú aquí. Hay sitio para los dos.')],bx=.5,musica='comica'),
 W([R(pose='cara',ojos='lado')],[L('sock','¿Quedarme? ¿Para siempre?')],bx=.35,musica='misterio',antes=.4,despues=.3),
 W([A('sock',185,1370,.40,suelo=1615,mira='der',pose='nervios',boca='O'),A('sock_verde',540,1370,.40,suelo=1615,pose='arriba'),A('sock_rey',890,1370,.40,suelo=1615,mira='izq',pose='nervios',boca='O')],[L('sock_verde','¡El lavado se acaba! ¡La puerta se va a cerrar!')],blur=0,bz=1.0,by=.5,camara='quieta',sacude=9,sacude_todo=True,antes=1.1,efectos=[['timbre',.05],['timbre',.75],['patada',.4]],musica='accion'),
 W([R(gestos=[[.15,'abre']])],[L('sock','¿Y cuándo se vuelve a abrir?')],bx=.35,musica='accion',sacude=4,sacude_todo=True),
 W([V(pose='nervios',gestos=[[.8,'mano_pecho']])],[L('sock_verde','Para ti... nunca más.',vel=.85)],bx=.6,camara='golpe',efectos=[['golpe_mas',0]],antes=.45,despues=.4,musica='tension'),
 W(D2(dict(pose='nervios',gestos=[[.8,'tu_d']]),dict(pose='nervios',gestos=[[1.7,'cara']])),[L('sock','Rayo, tienes que decidir. ¡Ya!')],musica='accion',antes=.35,despues=.7,sacude=4,sacude_todo=True)],
 cartela=dict(etiquetas=['CORRE A CASA','SE QUEDA DE REY'],pregunta='¿Qué hará Rayo?',actores=[dict(id='sock',fondo='calcetilandia',pose='nervios',escala=.68),dict(id='sock_rey',fondo='calcetilandia',pose='cara',escala=.45)])))
