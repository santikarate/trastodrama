# genera guion.json:  python3 guion.py
import json,os
V=dict(n=dict(sid=4,vel=1.02,tono=1),g=dict(sid=2,vel=1.0,tono=1.04),y=dict(sid=5,vel=1.05,tono=1.0),e=dict(sid=0,vel=1.0,tono=1.1))
P=[]
def p(n,L,cola,mu=None,ef=(),suby=None): P.append({k:v for k,v in dict(n=n,sitio='propio',suby=suby,lineas=[dict(id=i,espera=e,texto=' '.join(q[0] for q in tr),trozos=tr) for i,e,tr in L],cola=cola,musica=mu,efectos=[list(x) for x in ef]).items() if v is not None})
p('gancho',[('n1',.1,[['Un GPS aguantó diez años sin que le hicieran caso.',1.05,.25]]),('n2',.0,[['Anoche se vengó.',.88,0]])],.3,'tension',[('motor',0,3),('golpe','n2')],1640)
p('avisa',[('g1',.05,[['En cien metros, gire a la derecha.',1.0,0]]),('y1',.25,[['Calla. Yo sé un atajo.',1.12,0]])],.1,'comica',[('boton',0)],1640)
p('cruce',[('g2',.5,[['¡A la derecha!',1.18,0]])],.9,'comica',[('motor',0,2),('barrido',1.1)],1500)
p('callate',[('y2',.05,[['¡Que me sé el camino!',1.2,0]]),('g3',.45,[['Pues muy bien.',.85,0]])],.55,None,[('golpe','y2'),('apagon','g3+1.0')],1640)
p('campo',[],1.9,'noche',[('motor',0,1.8),('plof',.5),('plof',1.1)])
p('borde',[('y3',.55,[['¿Dónde estamos?',1.0,0]]),('g4',.5,[['En tu atajo.',.85,0]])],.55,'tension',[('barrido',0),('golpe_alto',.2)],1560)
p('razon',[('y4',.1,[['Vale... tenías razón.',.92,0]]),('g5',.4,[['Repítelo, que lo grabo.',1.02,0]]),('y5',.3,[['¡Tenías razón!',1.22,0]])],.25,'comica',[('ding','g5+1.3')],1640)
p('llega',[('g6',.25,[['Ha llegado a su destino.',.98,0]])],.2,'suave',[('motor',0,1.5),('ding',.1)],1560)
p('puerta',[('e1',.55,[['¿Paco?',.92,0]])],.35,'suave',[('timbre',0),('portazo',.35)],1560)
p('ex',[('y6',.1,[['¡Esta es la casa de mi ex!',1.15,0]])],.25,'tension',[('trueno',0)],1640)
p('fin',[('g7',.35,[['Yo también sé un atajo.',.88,0]])],2.1,'comica',[('arpegio','g7+1.5')],1300)
json.dump(dict(titulo='El GPS',voces=V,planos=P),open(os.path.dirname(os.path.abspath(__file__))+'/guion.json','w'),ensure_ascii=False,indent=1)
