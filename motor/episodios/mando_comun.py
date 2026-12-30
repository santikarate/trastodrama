import json,random
_s=open('/tmp/trastodrama/motor/episodios/mando_c1.py').read().split("V='mano'")[0]; exec(_s)
V='mano';P='peseta';T='tele';A='mano_a';B='mando';S='mando_s';D='mando_d';F='mando_f';PA='mando_v'
NE=dict(fondo='nevera',blur=6,bz=1.5,by=.667)
def de(i,**k): return iz(i,**dict(dict(x=800,mira='izq',delante=False),**k))
def baja(x,y=560,id='mano_a',t0=.1,t1=.6,sube=None,**k):   # mano desde arriba; yemas en (x,y+165)
    X=x-295; m=[[0,X,-1000],[t0,X,-1000],[t1,X,y]] if t1 else [[0,X,y]]
    if sube: m+=[[sube,X,y],[sube+.5,X,-1350]]
    else: m+=[[60,X,y]]
    return dict(dict(id=id,x=X,y=y,escala=.95,mueve=m,giro=[[0,-62],[60,-62]]),**k)
def cara(x,y,t,**k): return dict(dict(id='caramelo',x=x,y=y,escala=.42,mueve=[[0,x,-500],[t,x,-500],[t+.35,x,y],[t+.43,x,y-50],[t+.52,x,y]],giro=[[0,-160],[t,-160],[t+.35,14],[60,14]]),**k)
def guarda(E,n):
    for e in E['escenas']: e.setdefault('efectos',[])
    json.dump(E,open(f'/tmp/trastodrama/motor/episodios/{n}.json','w'),ensure_ascii=False,indent=1)
