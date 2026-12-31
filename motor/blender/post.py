import cv2,json,glob,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
TL=json.load(open('tl.json'));W,H,FPS=1080,1920,24;fo=ImageFont.truetype('/tmp/trastodrama/motor/fuentes/Montserrat.ttf',84);fo.set_variation_by_axes([900])
C={}
def sub(ws,j):
    k=(tuple(ws),j)
    if k not in C:
        tx=' '.join(ws);sz=1.;L=fo.getlength(tx);im=Image.new('RGBA',(int(L)+60,140));d=ImageDraw.Draw(im);x=30
        d.text((x,14),tx,font=fo,fill=(0,0,0,0),stroke_width=13,stroke_fill=(22,14,10,255))
        for i,w in enumerate(ws): d.text((x+fo.getlength(' '.join(ws[:i])+(' ' if i else '')),14),w,font=fo,fill=(255,214,40,255) if i==j else (255,255,255,255))
        a=np.array(im).astype('f4');a=a[:,:,[2,1,0,3]];C[k]=a
    return C[k]
def cur(t):
    for l in TL['L']:
        if l['t']-.03<=t<l['t']+l['d']+.16:
            ws=l['x'].split();n=np.array([len(w)+1.5 for w in ws]);c=np.r_[0,np.cumsum(n)/n.sum()];i=min(len(ws)-1,max(0,int(np.searchsorted(c,(t-l['t'])/l['d'],'right')-1)))
            g=[];a=0
            while a<len(ws):
                b=a+1
                while b<len(ws) and len(' '.join(ws[a:b+1]))<=15: b+=1
                g.append((a,b));a=b
            for a,b in g:
                if a<=i<b: return ws[a:b],i-a
fs=sorted(glob.glob('F/*.jpg'));p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','a.wav','-vf','eq=saturation=1.22:contrast=1.07:gamma=.97,unsharp=5:5:.5','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
for n,f in enumerate(fs):
    im=cv2.resize(cv2.imread(f),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4');c=cur(n/FPS)
    if c: a=sub(*c);h,w=a.shape[:2];x=(W-w)//2;y=1450;k=a[...,3:]/255;im[y:y+h,x:x+w]=im[y:y+h,x:x+w]*(1-k)+a[...,:3]*k
    p.stdin.write(np.clip(im,0,255).astype('u1').tobytes())
p.stdin.close();p.wait()
