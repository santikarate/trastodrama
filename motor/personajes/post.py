import cv2,numpy as np,json,shutil,glob,os
from PIL import Image,ImageDraw,ImageFilter
A='/home/claude/trastodrama/motor/'; R='/home/claude/e5/r/'
def sw(n,im): cv2.imwrite(A+f'assets/{n}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,93])
Z=dict(bm=[0]*4,be=[0]*4)
for n in ('bol','cuchara','cuchara_l','salero','guinda','eco'): sw(n+'_X',cv2.imread(R+n+'_X.png',-1)); json.dump(Z,open(A+f'assets/{n}.json','w'))
# delante del bol: por debajo del borde frontal
b=cv2.imread(R+'bol_X.png',-1); a=b[:,:,3]>40; ys,xs=np.where(a); x0,x1=xs.min(),xs.max(); cx=(x0+x1)/2; rx=(x1-x0)/2
wide=[y for y in range(ys.min(),ys.max()) if a[y].any() and np.ptp(np.where(a[y])[0])>2*rx*.985]; yc=np.mean(wide); ry=yc-ys.min(); print('bol',x0,x1,yc,ry)
Y,X=np.mgrid[0:b.shape[0],0:b.shape[1]]; low=yc+(ry-24)*np.sqrt(np.clip(1-((X-cx)/rx)**2,0,1)); m=np.clip(Y-low,0,1)*(1); d=b.copy(); d[:,:,3]=(d[:,:,3]*m).astype('u1'); sw('bol_d_X',d); json.dump(Z,open(A+'assets/bol_d.json','w'))
# pantallas ecografia
e=cv2.imread(R+'eco_X.png',-1); dk=(e[:,:,:3].max(2)<75)&(e[:,:,3]>200); k=cv2.morphologyEx(dk.astype('u1'),cv2.MORPH_OPEN,np.ones((25,25))); n,l,st,_=cv2.connectedComponentsWithStats(k); i=1+st[1:,4].argmax(); sx,sy,w,h=st[i,:4]; print('pant',sx,sy,w,h); M=cv2.GaussianBlur((l==i).astype('f4'),(0,0),2)
def pantalla(big):
    q=2; im=Image.new('L',(w*q,h*q),0); dr=ImageDraw.Draw(im); X,Y=w*q/2,h*q*.55; s=(1.0 if big else .50)*h*q
    f=Image.new('L',im.size,0); g=ImageDraw.Draw(f); g.pieslice((X-h*q*1.15,-h*q*.62,X+h*q*1.15,h*q*1.02+h*q*.0),48,132,fill=70); f=f.filter(ImageFilter.GaussianBlur(10)); rng=np.random.default_rng(4)
    base=np.array(f).astype('f4'); nz=cv2.GaussianBlur(rng.standard_normal(base.shape).astype('f4'),(0,0),4); nz/=nz.std(); base=base*(1+.45*nz); 
    B=lambda cx,cy,rx,ry,c:dr.ellipse((X+cx*s-rx*s,Y+cy*s-ry*s,X+cx*s+rx*s,Y+cy*s+ry*s),fill=c)
    # semilla: gota
    pts=[(X+.30*s*np.sin(t)*(1-.42*np.cos(t)*.9)*1.0,Y-(.36*s*np.cos(t))) for t in np.linspace(0,6.283,90)]; dr.polygon(pts,fill=205); B(.0,.10,.30,.27,205)
    for u in(-1,1):   # ojos cerrados, felices
        dr.arc((X+u*.125*s-.065*s,Y+.0*s-.05*s,X+u*.125*s+.065*s,Y+.0*s+.07*s),190,350,fill=30,width=int(.022*s)); B(u*.21,.11,.035,.022,165)
    dr.arc((X-.05*s,Y+.17*s,X+.05*s,Y+.24*s),20,160,fill=30,width=int(.018*s))
    if big:
        for u in(-1,1): dr.polygon([(X+u*x*s,Y+y*s) for x,y in((0,.085),(.05,.06),(.11,.075),(.17,.10),(.215,.075),(.235,.03),(.245,.09),(.21,.145),(.14,.165),(.06,.15),(0,.125))],fill=22)
    o=np.array(im.filter(ImageFilter.GaussianBlur(2.2))).astype('f4'); mk=np.array(im.point(lambda v:255 if v else 0).filter(ImageFilter.GaussianBlur(3))).astype('f4')/255; al=np.array(Image.new('L',im.size)); 
    v=base*(1-mk)+o*(1+.10*nz)*mk; gl=cv2.GaussianBlur(mk,(0,0),30)*50*(1-mk); v=np.clip(v+gl,0,255); v[(np.arange(v.shape[0])%8)<2]*=.86; v=cv2.resize(v,(w,h),interpolation=cv2.INTER_AREA)/255
    c=np.dstack([v*225+34,v*245+20,v*150+8]); r=e.copy().astype('f4'); mm=M[sy:sy+h,sx:sx+w,None]; r[sy:sy+h,sx:sx+w,:3]=r[sy:sy+h,sx:sx+w,:3]*(1-mm)+np.clip(c+e[sy:sy+h,sx:sx+w,:3]*.25,0,255)*mm; return r.astype('u1')
sw('eco_on_X',pantalla(0)); sw('eco_big_X',pantalla(1)); [json.dump(Z,open(A+f'assets/{n}.json','w')) for n in('eco_on','eco_big')]
# rey Rayo y Lana
cr=cv2.imread(R+'corona_X.png',-1).astype('f4')
for f in glob.glob(A+'assets/sock_*.webp'):
    b=os.path.basename(f)
    if b.startswith(('sock_rey','sock_verde')): continue
    im=cv2.imread(f,-1); q=b[5:]
    if q=='X.webp': al=cr[:,:,3:]/255; o=im.astype('f4'); oa=o[:,:,3:]/255; ra=al+oa*(1-al); rgb=(cr[:,:,:3]*al+o[:,:,:3]*oa*(1-al))/np.maximum(ra,1e-4); sw('sock_rey_X',np.dstack([rgb,ra*255]).clip(0,255).astype('u1'))
    else: shutil.copy(f,A+'assets/sock_rey_'+q)
    hs=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV); H=hs[:,:,0].astype(int); s_=hs[:,:,1]>45; bl=(H>95)&(H<128)&s_; rd=((H<8)|(H>168))&s_&(hs[:,:,1]>110); H2=np.where(bl,H-48,H); H2=np.where(rd,(H+20)%180,H2); bm=json.load(open(A+'assets/sock.json'))['bm']; hh,ww=H.shape; be=json.load(open(A+'assets/sock.json'))['be']; ck=(((H>=128)&(H<=175)&(hs[:,:,1]>12))|((H>=98)&(H<=175)&(hs[:,:,1]>6)&(hs[:,:,1]<=48))); ck[int((1-be[3])*hh):int((1-be[2])*hh),int(be[0]*ww):int(be[1]*ww)]=False; yb=slice(int((1-bm[3])*hh),int((1-bm[2])*hh)); xb=slice(int(bm[0]*ww),int(bm[1]*ww)); H2=np.where(ck,52,H2); hs[:,:,1]=np.where(ck,np.clip(hs[:,:,1]*.9+55,0,255),hs[:,:,1]); H2[yb,xb]=np.where(rd[yb,xb],H[yb,xb],H2[yb,xb]); hs[:,:,0]=H2.astype('u1'); sw('sock_verde_'+q[:-5],np.dstack([cv2.cvtColor(hs,cv2.COLOR_HSV2BGR),im[:,:,3]]))
for n in('sock_rey','sock_verde'): shutil.copy(A+'assets/sock.json',A+f'assets/{n}.json')
# fondos
for n in('tambor2','consulta','calcetilandia'):
    im=cv2.imread(f'/home/claude/v/bg/{n}.png')[:,:,:3]
    if n=='calcetilandia':
        h0=int(im.shape[0]*.70); o=cv2.morphologyEx(im,cv2.MORPH_OPEN,np.ones((9,1),'u1')); hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); 
        d=(im.astype(int)-o).max(2); k=((d<60)&(d>0)).astype('f4'); k[h0:]=0; k[int(im.shape[0]*.44):h0]*=(hs[int(im.shape[0]*.44):h0,:,2]>190); k=k[:,:,None]; im=(im*(1-k)+o*k).astype('u1'); g=cv2.GaussianBlur(im,(1,31),0,sigmaY=9); fl=(np.abs(g.astype(int)-im).max(2)<9).astype('f4'); fl[int(im.shape[0]*.40):]=0; fl=cv2.GaussianBlur(fl,(0,0),2)[:,:,None]; im=(im*(1-fl)+g*fl).astype('u1')
    cv2.imwrite(A+f'fondos/{n}.jpg',im,[1,93])
P=json.load(open(A+'personajes.json')); 
P['sock_rey']=dict(P['sock'],voz=dict(sid=5,tono=.93,vel=.94,fx='')); P['sock_verde']=dict(P['sock'],voz=dict(sid=3,tono=1,vel=1,fx=''))
P['guinda']=dict(voz={'sid':9},vaiven=0,ancho=.6); P['bol']=P['bol_d']=dict(voz={'sid':9},vaiven=0,ancho=1.2); P['salero']=dict(voz={'sid':9},vaiven=0,ancho=.5); P['cuchara_l']=P['cuchara']=dict(voz={'sid':9},vaiven=0)
for n in('eco','eco_on','eco_big'): P[n]=dict(voz={'sid':9},vaiven=0,ancho=1.0)
json.dump(P,open(A+'personajes.json','w'),ensure_ascii=False,indent=1)
S=[]
for n in ('bol','bol_d','eco_on','eco_big','sock_rey','sock_verde'):
    a=cv2.imread(A+f'assets/{n}_X.webp',-1); k=a[:,:,3:]/255.; S.append(cv2.resize((a[:,:,:3]*k+190*(1-k)).astype('u1'),(420,560)))
S.append(cv2.resize(cv2.imread(A+'fondos/calcetilandia.jpg'),(315,560))); cv2.imwrite('/tmp/pv.jpg',np.hstack(S))
