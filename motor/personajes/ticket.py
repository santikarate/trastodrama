# Objeto 'ticket' (papel de caja, Amor Maduro 4) y paso a motor/assets del decorado y las registradoras de super.py. uso: python3 ticket.py carpeta
import cv2,numpy as np,json,os,sys,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=sys.argv[1]; M=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); random.seed(4)
def F(z,w=800): f=ImageFont.truetype(M+'/fuentes/Montserrat.ttf',z); f.set_variation_by_axes([w]); return f
Wt,Ht=900,1700; x0,y0=360,230; im=Image.new('RGBA',(1620,2160)); sh=Image.new('RGBA',im.size)
zig=[(x0+i*45,y0+(18 if i%2 else 0)) for i in range(21)]+[(x0+Wt-i*45,y0+Ht-(18 if i%2 else 0)) for i in range(21)]
ImageDraw.Draw(sh).polygon([(x+14,y+20) for x,y in zig],fill=(20,14,30,110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
p=Image.new('RGBA',im.size); d=ImageDraw.Draw(p); d.polygon(zig,fill=(250,247,238,255)); K=(38,34,46)
c=lambda t,y,z,w=800,col=K:d.text((x0+(Wt-d.textlength(t,F(z,w)))/2,y),t,font=F(z,w),fill=col)
def fila(a,b,y,z=62): d.text((x0+60,y),a,font=F(z),fill=K); d.text((x0+Wt-60-d.textlength(b,F(z)),y),b,font=F(z),fill=K)
raya=lambda y:[d.rectangle((x0+60+i*40,y,x0+84+i*40,y+6),fill=(120,115,125)) for i in range(20)]
c('SUPERMERCADO',290,80,900); c('Pasillo 4: fruta',395,54,600); raya(485)
d.rounded_rectangle((x0+110,530,x0+Wt-110,740),36,fill=(214,30,48)); c('OFERTA 2x1',575,100,900,(255,255,255))
fila('1 plátano','0,25 €',800); fila('1 plátano','GRATIS',900); raya(1010); fila('Se lleva:','2',1045,84); raya(1175)
c('El segundo lleva',1240,64,700); c('BIGOTE',1310,130,900,(214,30,48))
X,Y=x0+Wt/2,1530
for u in(-1,1): d.polygon([(X+u*a*2.0,Y+b*1.7) for a,b in((0,-14),(30,-34),(66,-26),(98,-8),(126,-20),(140,-46),(146,-10),(126,26),(84,40),(36,34),(0,14))],fill=K)
for i in range(46): w=random.choice((5,9,13)); d.rectangle((x0+120+i*14.5,1680,x0+120+i*14.5+w,1790),fill=K)
a=np.array(p).astype('f4'); yy=np.arange(2160)[:,None,None]; a[:,:,:3]*=.955+.045*np.cos(yy/2160*9.5); im.alpha_composite(Image.fromarray(a.clip(0,255).astype('u1')))
sw=lambda n,i:(cv2.imwrite(f'{M}/assets/{n}_X.webp',i,[cv2.IMWRITE_WEBP_QUALITY,93]),json.dump(dict(bm=[0]*4,be=[0]*4),open(f'{M}/assets/{n}.json','w')))
sw('ticket',cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA))
# doblado: solo la mitad de arriba, con el doblez abajo (el bigote no se ve todavia)
t=np.array(im); f=t.copy(); f[1195:]=0; k=np.linspace(0,1,45)[:,None,None]; f[1150:1195,:,:3]=(f[1150:1195,:,:3]*(1-.38*k**2)).astype('u1')
s2=Image.new('RGBA',im.size); ImageDraw.Draw(s2).rectangle((x0+16,1100,x0+Wt+14,1212),fill=(20,14,30,120)); s2=s2.filter(ImageFilter.GaussianBlur(12)); s2.alpha_composite(Image.fromarray(f)); sw('ticket_d',cv2.cvtColor(np.array(s2),cv2.COLOR_RGBA2BGRA))
for n in('caja','caja_on'): sw(n,cv2.imread(f'{R}/{n}_X.png',-1))
cv2.imwrite(M+'/fondos/super.jpg',cv2.imread(R+'/super.png')[:,:,:3],[1,93])
P=json.load(open(M+'/personajes.json'))
for n in('ticket','ticket_d','caja','caja_on'): P[n]=dict(voz=dict(sid=9),vaiven=0,ancho=1.0)
json.dump(P,open(M+'/personajes.json','w'),ensure_ascii=False,indent=1)
