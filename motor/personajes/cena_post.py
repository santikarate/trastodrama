import cv2,json,shutil
R='/tmp/rv/';A='/tmp/trastodrama/motor/assets/'
def c(f,o):
    im=cv2.imread(f,-1)
    if im is None: print('falta',f); return
    cv2.imwrite(o,cv2.resize(im,(1620,2160),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_WEBP_QUALITY,93])
OB=['campana','plato_f','tapa_c']; B=['berenjena','zanahoria','patata','rabano','pepino']
for n in B+['berenjena_r','berenjena_s','zanahoria_s','patata_s']+OB:
    for q in (['X'] if n in OB else ['X','A','E','O','W','blink','gL']): c(f'{R}{n}_{q}.png',f'{A}{n}_{q}.webp')
    shutil.copy(f'{R}{n}.json',f'{A}{n}.json')
for n in B:
    for q in('upper','fore'): c(f'{R}{n}_{q}.png',f'{A}{n}_{q}.webp')
cv2.imwrite('/tmp/trastodrama/motor/fondos/restaurante.jpg',cv2.imread(R+'restaurante.png')[:,:,:3],[1,93])
f='/tmp/trastodrama/motor/personajes.json'; P=json.load(open(f)); V=lambda s,t,v:dict(sid=s,tono=t,vel=v,fx='')
D=dict(berenjena=(V(0,.97,.92),[1.0,-.55]),zanahoria=(V(2,1.06,1.0),[.82,-.30]),patata=(V(6,1.0,1.02),[1.02,-.50]),rabano=(V(8,1.14,1.05),[.88,-.35]),pepino=(V(3,.95,.92),[.80,-.35]))
for n,(v,b) in D.items():
    for k in [n,n+'_s',n+'_r']:
        if k==n or k in('berenjena_r','berenjena_s','zanahoria_s','patata_s'): P[k]=dict(voz=v,brazos=b,**({} if k==n else {'piel':n}))
for n in OB: P[n]=dict(voz={'sid':9},vaiven=0,ancho=1.0)
json.dump(P,open(f,'w'),ensure_ascii=False,indent=1)
