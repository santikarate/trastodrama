import cv2,json,shutil
s=open('/tmp/herpost.py').read().split("N=[")[0]; exec(s)
def c(f,o):
    im=cv2.imread(f,-1)
    if im is None: print('falta',f); return
    cv2.imwrite(o,cv2.resize(im,(1620,2160),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_WEBP_QUALITY,93])
OB=['ataud','ataud_ab','factura','pala']
for n in ['gemelo','padrino','suegra','jardinero_s','pine_s','papa_r']+OB:
    for q in (['X'] if n in OB else ['X','A','E','O','W','blink','gL']): c(f'{R}{n}_{q}.png',f'{A}{n}_{q}.webp')
    shutil.copy(f'{R}{n}.json',f'{A}{n}.json')
cv2.imwrite('/tmp/trastodrama/motor/fondos/cementerio.jpg',cv2.imread(R+'cementerio.png')[:,:,:3],[1,93])
f='/tmp/trastodrama/motor/personajes.json'; P=json.load(open(f)); V=lambda s,t,v:dict(sid=s,tono=t,vel=v,fx='')
P['gemelo']=dict(voz=V(9,1.02,.95),brazos=[1.0,-.45],piel='sandia'); P['padrino']=dict(voz=V(7,.90,.92),brazos=[.92,-.50],piel='uva'); P['suegra']=dict(voz=V(0,1.02,.90),brazos=[.95,-.60],piel='pera')
P['jardinero_s']=dict(P['jardinero']); P['pine_s']=dict(P['pine'],piel='pine'); P['papa_r']=dict(P['papa'])
for n in OB: P[n]=dict(voz={'sid':9},vaiven=0,ancho=1.0)
json.dump(P,open(f,'w'),ensure_ascii=False,indent=1)
