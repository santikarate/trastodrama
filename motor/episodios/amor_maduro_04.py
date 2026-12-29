# Genera amor_maduro_04.json. Se ejecuta desde motor/episodios
import json
def A(id,x=540,y=1070,e=.86,**k): return dict(id=id,x=x,y=y,escala=e,**k)
def L(q,t,**k): return dict(quien=q,texto=t,**k)
def E(ac,li=(),**k): return dict(dict(fondo='super',antes=.2,despues=.15,encimera=1470,color_encimera=[60,40,150],bx=.5,by=.5,actores=ac,lineas=list(li)),**k)
G=lambda **k:A('groom',540,1120,.86,**k); D=lambda **k:A('lemon',540,1050,.86,**k)
CJ=lambda n='caja',**k:A(n,250,1360,.40,delante=True,**k); P=lambda **k:A('pine',690,1100,.72,**k)
par=lambda a,b:[A('groom',262,1130,.66,mira='der',**a),A('lemon',812,1165,.63,mira='izq',**b)]
T=dict(encimera=None,blur=18)
json.dump(dict(serie='Amor Maduro',titulo='Capítulo 4: El ticket',gancho='¿Devuelve a su hijo?',escenas=[
 E([A('groom',700,1100,.5,suelo=1480,mira='izq',pose='nervios',gestos=[[.15,'abre'],[1.2,'nervios']],boca='O',anda=True,mueve=[[0,560,1100],[1.9,790,1100]]),A('lemon',330,1220,.5,suelo=1480,mira='der',pose='empuja',anda=True,mueve=[[0,170,1220],[1.9,400,1220]])],[L('narradora','Una madre compró un hijo en el súper.',sub='Una madre compró… un hijo en el súper.')],titulo=True,encimera=None,antes=.1,despues=0,blur=3,bz=1.3,by=.655,camara='quieta',musica='comica',efectos=[['golpe',0]]),
 E([A('pine',860,1150,.52,mira='izq',pose='jarra',gestos=[[1.75,'susto']]),A('lemon',215,1190,.50,mira='der',pose='reposo',gestos=[[1.4,'empuja']],embiste=[1.45,70]),A('groom',500,1190,.50,pose='nervios',gestos=[[1.55,'susto']],bocas=[[1.55,'O']],embiste=[1.55,110],tiembla=1.5)],[L('narradora','Tres años después, fue a devolverlo.')],antes=.1,despues=.15,blur=3,bz=1.0,by=.5,camara='quieta',efectos=[['plof',1.62]],musica='comica'),
 E([D(gestos=[[.15,'habla1'],[1.7,'jarra']])],[L('lemon','Quiero devolver a este hijo. Ha vuelto el auténtico.')],musica='comica'),
 E([P(gestos=[[.15,'tu_i']]),CJ()],[L('pine','¿Tiene el ticket?')],bx=.6,musica='comica'),
 E([A('groom',262,1130,.66,mira='der',gestos=[[.1,'cara'],[1.35,'reposo']]),A('pine',812,1130,.58,mira='izq',pose='reposo',gestos=[[1.35,'mano_pecho']])],[L('groom','¿Usted no era el médico?',pausa=.25),L('pine','Por las noches soy cajera.')],musica='comica'),
 E([A('lemon',400,1130,.70,pose='reposo',gestos=[[.2,'pregunta'],[1.4,'tu_d']]),A('ticket_d',881,1165,.2,entra=.2,mueve=[[.2,800,1650],[.6,881,1165],[1.4,881,1165],[1.8,1350,1200]],giro=[[.2,-20],[.6,6]])],[L('lemon','Aquí está el ticket.')],antes=.3,min=1.95,musica='comica',efectos=[['barrido',.2]]),
 E(par(dict(pose='susto',gestos=[[1.4,'mano_pecho']]),dict(pose='jarra',gestos=[[1.7,'plan']])),[L('groom','¿Lo has guardado tres años?',sub='¿Lo has guardado… tres años?',pausa=.25),L('lemon','Por si salías malo.')],bx=.4,musica='comica',despues=.25),
 E([G(gestos=[[.1,'abre'],[.9,'mano_pecho']])],[L('groom','¡Mamá, soy de la familia!')],bx=.35,musica='triste'),
 E([D(pose='jarra',ojos='lado')],[L('lemon','Eres del pasillo cuatro.',sub='Eres del pasillo 4.')],musica='comica',camara='golpe',efectos=[['golpe_alto',0]],despues=.25),
 E([P(pose='plan',gestos=[[1.75,'tu_i']]),CJ(hasta=1.7),CJ('caja_on',entra=1.7)],[L('pine','No puedo devolverle el dinero. Falta uno.')],bx=.6,musica='misterio',efectos=[['boton',1.65],['timbre',1.72]]),
 E([A('ticket_d',540,1180,.98,mueve=[[0,540,1230],[.35,540,1180]])],[L('pine','Era un dos por uno. Usted se llevó dos.')],**T,musica='misterio',camara='acerca'),
 E([G(pose='susto',gestos=[[.8,'mano_pecho']])],[L('groom','¿Tengo un hermano?')],bx=.35,camara='golpe',sacude=8,efectos=[['golpe_mas',0]],antes=.3,despues=.25,musica='tension'),
 E([A('ticket_d',540,1180,.98,hasta=.95),A('ticket',540,1180,.98,entra=.95,mueve=[[.95,540,1180],[1.4,540,760]])],[L('pine','Igual que usted. Pero con bigote.')],**T,musica='misterio',camara='quieta',efectos=[['tapa',.95],['barrido',1.0]],despues=.35),
 E([G(pose='susto')],[L('groom','¡Como el bebé de mi novia!')],bx=.35,camara='golpe',sacude=8,efectos=[['suspiro',0]],antes=.3,musica='tension'),
 E(par(dict(pose='tu_d',gestos=[[1.6,'reposo']]),dict(pose='nervios',tiembla=2,ojos='lado',gestos=[[1.7,'cara']])),[L('groom','Mamá, ¿qué has hecho con el otro?')],bx=.4,camara='acerca',efectos=[['golpe_alto',0],['glup',1.75]],antes=.25,despues=.75,musica='tension')],
 cartela=dict(etiquetas=['A: LO ESCONDE ELLA','B: SE ESCAPÓ'],pregunta='¿Dónde está el otro?',actores=[dict(id='lemon',fondo='super',pose='nervios',escala=.66),dict(id='groom',fondo='super',pose='cara',escala=.62)])),open('amor_maduro_04.json','w'),ensure_ascii=False,indent=1)
