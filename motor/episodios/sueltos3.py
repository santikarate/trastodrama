# Clona el repo en /tmp/trastodrama (rutas fijas). Genera los sueltos "La de la vergüenza", "El táper que no volvió" y "La quinta vez"
exec(open('/tmp/trastodrama/motor/episodios/mando_comun.py').read())
def ac(i,x,s,b,suelo,**k): return dict(dict(id=i,x=x,y=round(suelo-b*443*s),escala=s,suelo=suelo),**k)
def car(p,**k): return dict(dict(sobre=True,texto='FIN',pregunta=p,musica='comica',dura=3.2),**k)
# ---------- croqueta
ME=dict(fondo='salon',bz=1.35,by=.46,bx=.42,blur=9,encimera=1215,color_encimera=[52,78,128])
F0=1385
pl=lambda **k: dict(dict(id='plato',x=540,y=F0+4,escala=.55,delante=True),**k)
cro=lambda i='croqueta',s=.74,x=540,**k: ac(i,x,s,1.02,F0,**dict(dict(delante=False,pose='jarra'),**k))
ace=lambda x=880,s=.44,**k: ac('aceituna',x,s,1.10,F0+45,delante=False,mira='izq',**k)
def md(m,x0=1750,y=760,id='mano',**k): return dict(dict(id=id,x=x0,y=y,escala=.8,mueve=m),**k)
der=lambda t0,t1,x=850,y=420,**k: md([[0,1750,y],[t0,1750,y],[t0+.4,x,y],[t1,x,y],[t1+.35,1750,y]],y=y,**k)
E=dict(serie='La de la vergüenza',titulo='La de la vergüenza',gancho='La de la vergüenza',bajo_gancho='Todos la miran. Nadie se atreve.',escenas=[
 esc(ME,[pl(),cro('croqueta_s',pose='nervios')],[('croqueta_s','Llevo dos horas sola en este plato.',dict(vel=1.08)),('croqueta_s','Y nadie se atreve.',dict(vel=.86,espera=.35))],titulo=True,musica='tension',efectos=[['golpe',0]],despues=.25),
 esc(ME,[pl(),cro(ojos='lado'),der(.0,1.5),baja(330,y=250,t0=1.6,t1=2.0,sube=3.4)],[(V,'Cómetela tú.',dict(vel=1.0,espera=.35)),(A,'No, no. Tú.',dict(vel=1.02,espera=.45))],musica='comica',efectos=[['vuelo',0],['vuelo',1.6]],despues=.25),
 esc(ME,[pl(),cro(x=400,s=.6,pose='jarra',mira='der'),ace(x=850,s=.52)],[('aceituna','¿Qué les has hecho?',dict(vel=.95)),('croqueta','Soy la de la vergüenza.',dict(vel=1.0,espera=.2)),('croqueta','Intocable.',dict(vel=.8,espera=.3))],musica='comica',efectos=[['magia',4.2]],despues=.2),
 esc(ME,[pl(),cro('croqueta_s',s=.6,x=350,mira='der',pose='jarra',tiembla=2),md([[0,1750,850],[.3,1350,850],[1.7,870,850],[2.02,850,850],[2.1,980,930],[2.4,1800,930]]),baja(790,y=800,t0=1.85,t1=2.0,sube=2.6)],[(A,'¡Te he visto!',dict(vel=1.25,espera=2.0)),(V,'¡Iba a por una servilleta!',dict(vel=1.25,espera=.1))],rotulo='UNA HORA DESPUÉS',rotulo_t=80,rotulo_y=300,rotulo_dura=1.5,musica='misterio',ambiente=.8,efectos=[['toc',2.02],['golpe',2.02]],despues=.2),
 esc(ME,[pl(),cro(pose='mano_pecho')],[('croqueta','¿Lo ves? Me adoran.',dict(vel=.92,espera=.1))],musica='suave',despues=.15),
 esc(ME,[pl(),cro('croqueta_s',ojos='lado')],[(V,'Venga. A medias.',dict(vel=.95,espera=.2)),('croqueta_s','¿A medias de qué?',dict(vel=1.0,espera=.55))],musica='silencio',camara='acerca',despues=.35),
 esc(ME,[pl(),cro('croqueta_m',pose='abre',tiembla=3)],[('croqueta_m','Ah.',dict(vel=.8,espera=1.0))],flash=True,sacude=18,camara='golpe',musica='silencio',efectos=[['patada',0],['golpe_mas',.05]],despues=.6),
 esc(ME,[pl(),cro('croqueta_m',ojos='lado'),der(.0,1.5),baja(330,y=250,t0=1.5,t1=1.9,sube=3.2)],[(V,'Cómetela tú.',dict(vel=1.0,espera=.35)),(A,'No, no. Tú.',dict(vel=.92,espera=.35))],musica='comica',efectos=[['vuelo',0],['vuelo',1.5]],despues=.3),
 esc(ME,[pl(),cro('croqueta_m',s=.15,x=450),ace(x=850,s=.52)],[(V,'¿Partimos la miga?',dict(vel=.95,espera=1.5)),('croqueta_m','Ay, madre.',dict(vel=1.15,espera=.45))],rotulo='A LAS TRES DE LA MAÑANA',rotulo_t=72,rotulo_y=300,rotulo_dura=1.7,musica='comica',ambiente=.72,efectos=[['plof',.1]],despues=.35),
 esc(ME,[pl(),ac('aceituna',540,.74,1.10,F0,delante=False),dict(cro('croqueta_m',s=.12,x=240))],[('aceituna','A mí ni me han mirado.',dict(vel=.82,espera=.45))],musica='triste',ambiente=.72,despues=.3),
],cartela=car('Mándaselo a quien siempre\ndeja la última'))
guarda(E,'suelto_croqueta')
# ---------- taper
AR=dict(fondo='armario',bz=1.0,by=.5,blur=5); S0=1530
tp=lambda i='taper',x=790,s=.60,**k: ac(i,x,s,1.18,S0,**dict(dict(mira='izq' if x>600 else 'der',pose='jarra'),**k))
ta=lambda i='tapaz',x=280,s=.60,**k: ac(i,x,s,1.12,S0,mira='der' if x<600 else 'izq',**k)
def ro(h='taper',s=.60,**k): return dict(dict(id='tapa_r',x=540,y=600,escala=s*1.06,pegado=[h,0,-430]),**k)
E=dict(serie='El táper que no volvió',titulo='El táper que no volvió',gancho='Dijo que volvía el lunes',bajo_gancho='De eso hace tres años',escenas=[
 esc(AR,[ta('tapa_n',x=540,s=.84)],[('tapa_n','Mi marido salió con unas lentejas.',dict(vel=1.05)),('tapa_n','Hace tres años.',dict(vel=.84,espera=.4))],titulo=True,musica='triste',efectos=[['golpe',0]],despues=.3),
 esc(AR,[ta(pose='jarra'),tp(mueve=[[0,1400,1217],[.75,1400,1217],[1.25,790,1217]]),ro()],[('taper','Cariño. Ya estoy en casa.',dict(vel=.98,espera=1.3)),('tapaz','¡¿Dónde has estado?!',dict(vel=1.25,espera=.15))],musica='tension',efectos=[['toc',.1],['toc',.4],['barrido',.75]],despues=.15),
 esc(AR,[tp(x=540,s=.82,pose='abre'),ro(s=.82)],[('taper','En casa de tu cuñada.',dict(vel=1.0)),('taper','No me devolvía.',dict(vel=.88,espera=.3))],musica='comica',despues=.15),
 esc(AR,[ta(x=540,s=.84)],[('tapaz','¿Y eso que llevas en la cabeza?',dict(vel=.9,espera=.25))],musica='silencio',camara='acerca',despues=.1),
 esc(AR,[tp('taper_s',x=540,s=.82,pose='nervios'),ro('taper_s',s=.82)],[('taper_s','¿El qué?',dict(vel=1.05,espera=.2)),('tapa_r','Hola.',dict(vel=.9,espera=.55))],musica='silencio',efectos=[['magia',1.4]],despues=.45),
 esc(AR,[ta(),tp('taper_s',pose='jarra'),dict(id='tapa_r',x=790,y=890,escala=.64,mueve=[[0,790,935],[2.0,790,935],[2.25,700,420],[2.7,300,-500]],giro=[[0,0],[2.0,0],[2.7,-300]])],[('tapaz','¡Si ni siquiera es de tu talla!',dict(vel=1.28))],musica='tension',camara='golpe',sacude=8,efectos=[['golpe',0],['tapa',2.0],['vuelo',2.05]],min=2.9,despues=.6),
 esc(AR,[tp(x=540,s=.82,pose='mano_pecho')],[('taper','Se me salía el caldo por todas partes.',dict(vel=1.08)),('taper','Vuelve conmigo. Tú y yo encajamos.',dict(vel=.88,espera=.4))],musica='triste',despues=.2),
 esc(AR,[ta('tapa_n',x=540,s=.84,ojos='lado')],[('tapa_n','Ya. Es que...',dict(vel=.88,espera=.5))],musica='triste',despues=.45),
 esc(AR,[dict(ac('film',620,.62,1.60,S0),mueve=[[0,1500,1090],[.3,1500,1090],[.9,730,1090]]),ta('tapa_n',x=250,s=.5,ojos='lado')],[('film','Cariño, ¿quién es?',dict(vel=.85,espera=1.0))],musica='tension',efectos=[['barrido',.3],['golpe_mas',.95]],despues=.4),
 esc(AR,[tp('taper_s',x=540,s=.82,pose='cara',tiembla=3)],[('taper_s','¡¿El film transparente?!',dict(vel=1.22)),('taper_s','¡Si ese se pega a cualquiera!',dict(vel=1.2,espera=.15))],musica='comica',camara='golpe',efectos=[['golpe',0]],despues=.15),
 esc(AR,[ta(x=200,s=.46),tp('taper_s',x=800,s=.56,pose='plan'),dict(ac('film',480,.56,1.60,S0),mueve=[[0,480,1133],[1.35,480,1133],[1.55,770,1100],[9,770,1100]],giro=[[0,0],[1.35,0],[1.55,14],[9,14]])],[('film','Eso es mentira.',dict(vel=.9)),('film','Uy. Perdón.',dict(vel=.95,espera=.9)),('tapaz','Siempre igual.',dict(vel=.85,espera=.35))],musica='silencio',efectos=[['plof',1.5],['tapa',1.52]],despues=.3),
],cartela=car('Mándaselo a quien no te ha\ndevuelto el táper'))
guarda(E,'suelto_taper')
# ---------- nevera
OF=dict(NE,ambiente=.64); N0=1362
le=lambda x=190,s=.44,**k: ac('leche',x,s,1.5,N0,**k)
yo=lambda x=545,s=.44,i='yogurt',**k: ac(i,x,s,1.378,N0,**k)
hu=lambda x=890,s=.44,**k: ac('huevo',x,s,1.23,N0,**k)
def cruza(a,x1,t0=.9,t1=1.5,alto=0): x,y=a['x'],a['y']; a['mueve']=[[0,x,y],[t0,x,y],[(t0+t1)/2,(x+x1)/2,y-alto],[t1,x1,y],[9,x1,y]]; return a
E=dict(serie='La quinta vez',titulo='La quinta vez',gancho='¡Que abre otra vez!',bajo_gancho='Lo que pasa cuando cierras la nevera',escenas=[
 esc(OF,[le(pose='susto'),yo(pose='nervios'),hu(pose='arriba',salta=.3)],[('huevo','¡Que viene otra vez! ¡Todos guapos!',dict(vel=1.25))],titulo=True,musica='tension',camara='golpe',efectos=[['patada',0]],despues=.1),
 esc(NE,[le(pose='jarra'),yo(i='yogurt_f',pose='abre'),hu(pose='mano_pecho')],[(V,'No hay nada.',dict(vel=.85,espera=1.3))],flash=True,musica='silencio',camara='quieta',efectos=[['cajon',0],['magia',.15]],despues=.5),
 esc(OF,[ac('huevo',540,.86,1.23,N0,pose='abre',tiembla=2)],[('huevo','¡¿Cómo que nada?!',dict(vel=1.3,espera=.25))],musica='comica',camara='golpe',sacude=12,efectos=[['portazo',0]],despues=.15),
 esc(OF,[le(x=290,s=.62,mira='der',pose='jarra'),yo(x=790,s=.62,mira='izq')],[('yogurt','Es la quinta vez en diez minutos.',dict(vel=1.05)),('leche','¿Qué espera? ¿Que hayamos criado?',dict(vel=.92,espera=.3))],musica='comica',despues=.2),
 esc(OF,[cruza(le(),880),yo(pose='nervios'),cruza(hu(pose='arriba'),200,alto=260)],[('huevo','¡Cambiaos de sitio! ¡A ver si cuela!',dict(vel=1.28))],musica='accion',efectos=[['vuelo',.9],['toc',1.5]],min=2.0,despues=.15),
 esc(NE,[hu(x=200,pose='jarra'),yo(i='yogurt_f',pose='arriba'),le(x=880,pose='abre')],[(V,'Anda... ¿Y esto?',dict(vel=.95,espera=.9)),(V,'Ah, no. Lo mismo.',dict(vel=.88,espera=.9))],flash=True,musica='silencio',camara='quieta',efectos=[['cajon',0],['magia',.15]],despues=.4),
 esc(OF,[ac('huevo',540,.86,1.23,N0,pose='jarra')],[('huevo','Se acabó. Yo me lanzo.',dict(vel=.92,espera=.3))],musica='tension',sacude=10,efectos=[['portazo',0]],despues=.15),
 esc(NE,[ac('huevo',540,.95,1.23,N0,pose='arriba',salta=.1),],[('huevo','¡Soy una tortilla! ¡Cómeme, cobarde!',dict(vel=1.28,espera=.35)),(V,'Uf. Qué pereza.',dict(vel=.84,espera=.6))],flash=True,musica='accion',camara='golpe',efectos=[['cajon',0]],despues=.35),
 esc(OF,[le(x=190,s=.44,mira='der'),yo(x=420,s=.44,mira='der'),dict(ac('pizza',790,.60,1.74,N0,mira='izq'),mueve=[[0,790,-700],[1.5,790,-700],[1.95,790,898],[2.05,790,860],[2.15,790,898]])],[('pizza','Hola. ¿Me hacéis sitio?',dict(vel=.95,espera=2.3))],rotulo='UNA PIZZA DESPUÉS',rotulo_t=82,rotulo_y=300,rotulo_dura=1.5,musica='suave',efectos=[['plof',1.95]],despues=.2),
 esc(NE,[dict(ac('pizza',540,.74,1.74,N0),mueve=[[0,540,790],[1.0,540,790],[1.4,1700,700]]),md([[0,1800,760],[.5,1800,760],[.95,860,760],[1.0,860,760],[1.4,2020,670]],escala=.85)],[(V,'¡Hombre! ¡Una pizza!',dict(vel=1.08,espera=.15))],flash=True,musica='accion',camara='quieta',efectos=[['cajon',0],['vuelo',1.0]],min=1.6,despues=.3),
 esc(OF,[le(pose='abre'),yo(),hu(pose='cara',tiembla=3)],[('huevo','¡Llevaba aquí cuatro minutos!',dict(vel=1.28,espera=.25))],musica='comica',sacude=10,efectos=[['portazo',0]],despues=.15),
 esc(OF,[ac('yogurt',540,.86,1.378,N0,pose='reposo')],[('yogurt','Yo llevo desde octubre.',dict(vel=.82,espera=.6))],musica='triste',camara='acerca',despues=.35),
],cartela=car('Mándaselo a quien abre la nevera\npor si ha cambiado algo'))
guarda(E,'suelto_nevera')
