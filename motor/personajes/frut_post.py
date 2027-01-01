import cv2,json,shutil,os
R='/tmp/rv/';A='/tmp/trastodrama/motor/assets/'
N=['pera','pera_n','perajoven','kiwi','kiwi_s','jardinero','uva','uva_s','sandia','sandia_s','papa','sombrero']
base=lambda f:f if os.path.exists(f) else f.replace(R,'/home/claude/v/r/')
def c(f,o):
    im=cv2.imread(base(f),-1)
    if im is None: print('falta',f); return
    im=cv2.resize(im,(1620,2160),interpolation=cv2.INTER_CUBIC); cv2.imwrite(o,im,[cv2.IMWRITE_WEBP_QUALITY,93])
for n in N:
    for q in (['X'] if n=='sombrero' else ['X','A','E','O','W','blink','gL']): c(f'{R}{n}_{q}.png',f'{A}{n}_{q}.webp')
    shutil.copy(base(f'{R}{n}.json'),f'{A}{n}.json')
for n in('pera','kiwi','uva','sandia'):
    for q in('upper','fore'): c(f'{R}{n}_{q}.png',f'{A}{n}_{q}.webp')
j=cv2.imread(base(R+'jardin.png'))[:,:,:3]; cv2.imwrite('/tmp/trastodrama/motor/fondos/jardin.jpg',j,[1,93]); print(j.shape)
f='/tmp/trastodrama/motor/personajes.json'; P=json.load(open(f))
V=lambda s,t,v:dict(sid=s,tono=t,vel=v,fx='')
def p(ns,v,b,**k):
    for n in ns: P[n]=dict(voz=v,brazos=b,**k)
p(['pera','pera_n'],V(2,.97,.95),[.92,-.55]); p(['perajoven'],V(2,1.08,1.0),[.92,-.55],piel='pera')
p(['kiwi','kiwi_s'],V(3,1.02,1.05),[.92,-.45]); p(['jardinero'],V(6,.97,.95),[.92,-.45],piel='kiwi')
p(['uva','uva_s'],V(8,1.08,1.0),[.92,-.50]); p(['sandia','sandia_s'],V(5,1.0,1.0),[1.0,-.45]); p(['papa'],V(9,.90,.90),[1.0,-.45],piel='sandia')
for k in('pera_n','kiwi_s','uva_s','sandia_s'): P[k]['piel']=k[:-2]
P['sombrero']=dict(voz={'sid':9},vaiven=0,ancho=.9)
json.dump(P,open(f,'w'),ensure_ascii=False,indent=1)
