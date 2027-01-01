"""Música y efectos sintetizados. Cada escena elige "musica" y "efectos"."""
import numpy as np,wave
SR=48000; rng=np.random.default_rng(1)
def add(b,x,t,g=1):
    i=int(t*SR)
    if i<0 or i>=len(b): return
    x=x[:len(b)-i]; b[i:i+len(x)]+=x*g
def env(n,a,r): e=np.ones(n);a=min(n,int(a*SR));r=min(n,int(r*SR)); e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r)**1.5; return e
f=lambda m:440*2**((m-69)/12)
def lp(x,k): 
    F=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F/(1+(q/k)**4),len(x))
def bp(x,a,b): F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR); F[(q<a)|(q>b)]=0; return np.fft.irfft(F,len(x))
def organ(m,d): 
    t=np.arange(int(d*SR))/SR; x=sum(a*np.sin(2*np.pi*f(m)*h*t+h) for h,a in((.5,.35),(1,1),(2,.55),(3,.25),(4,.3),(6,.1),(8,.1))); return x*env(len(t),.03,.12)*(1+.05*np.sin(2*np.pi*5.5*t))
def strings(m,d,a=.06,r=.3,cut=3200,vib=.006):
    t=np.arange(int(d*SR))/SR; x=0
    for k in(-.09,-.03,.04,.1):
        ph=np.cumsum(f(m+k)*(1+vib*np.sin(2*np.pi*5.6*t+k*30)*np.minimum(1,t/.4)))/SR+rng.random(); x=x+2*(ph%1)-1
    return lp(x,cut)*env(len(t),a,r)*.4
def piano(m,d=1.6):
    t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f(m)*h*(1+.0004*h*h)*t)*np.exp(-t*(1.6+h*.9))/h**1.2 for h in range(1,9))*env(len(t),.003,.1)
def timp(m,d=1.5): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f(m)*t*(1+.03*np.exp(-t*20)))*np.exp(-t*3.2)+lp(rng.standard_normal(len(t)),500)*np.exp(-t*30)

AC=dict(menor=(48,55,60,63,66),alto=(51,58,63,66),mas=(54,60,66,72),triste=(45,57,60,64),fin=(45,52,57,60,64,69,76))
def golpe(b,t,ch,d=1.,g=1):
    for m in ch: add(b,strings(m,d,.01,d*.6,4200),t,.17*g); add(b,piano(m-12),t,.13*g)
    add(b,timp(min(ch)-12),t,.55*g)
def pizz(m,d=.4): return piano(m,d)*np.exp(-np.arange(int(d*SR))/SR*9)
def caja(m,d=1.4):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f(m+12)*t)+.4*np.sin(2*np.pi*f(m+12)*3.01*t)*np.exp(-t*6))*np.exp(-t*3.2)
def musica(b,k,a,z):
    if k=='boda':
        t=a
        for m,d in [(67,.75),(72,.75),(71,.4),(69,.4),(67,.75),(76,.75),(74,.75),(72,1.4)]*4:
            if t+d>z: break
            add(b,organ(m,d+.05),t,.085); t+=d
    elif k in('tension','misterio'):
        R=[(48,55,60,63),(44,56,60,63),(46,53,58,62),(43,55,59,62)]; t=a; i=0
        while t<z-.3: d=min(2.6,z-t+.2); [add(b,strings(m,d,.4,.5,1400),t,.05) for m in R[i%4]]; add(b,pizz(R[i%4][0]-12,.6),t,.35); add(b,pizz(R[i%4][0]-12,.6),t+1.3,.25); t+=2.6; i+=1
    elif k=='noche':
        N=[72,75,79,75,71,74,79,74,68,72,75,72,67,71,74,71]; t=a; i=0
        while t<z-.2: add(b,caja(N[i%16]),t,.10); t+=.42; i+=1
        t=a
        while t<z-.3: d=min(3,z-t+.2); [add(b,strings(m,d,.5,.6,1100),t,.04) for m in(43,51,55)]; t+=3
    elif k=='comica':
        N=[60,63,60,66,60,63,67,66,60,63,60,68,67,63,62,59]; t=a; i=0
        while t<z-.1: add(b,pizz(N[i%16]),t,.26); t+=.28; i+=1
    elif k=='triste':
        t=a; N=[(69,.5),(72,.5),(76,.9),(74,.45),(72,.45),(71,.9),(69,.6),(67,.5),(71,.5),(74,.9),(72,1.1)]; i=0
        while t<z-.2: m,d=N[i%11]; add(b,piano(m,2),t,.2); t+=d; i+=1
        [add(b,strings(m,z-a+.2,.6,.5,1500),a,.045) for m in(45,57,60,64)]
    elif k=='accion':
        t=a; i=0
        while t<z-.1: add(b,pizz(36+(i%8==6)*3,.3),t,.5); add(b,strings((60,63)[i%2],.2,.01,.1,3500),t,.10); t+=.2; i+=1
def ruido(d,a,b_): return bp(rng.standard_normal(int(d*SR)),a,b_)
def efecto(b,m,k,t,d=1.5):
    n=lambda x:np.arange(int(x*SR))/SR
    if k in('golpe','golpe_alto','golpe_mas'): golpe(m,t,AC[{'golpe':'menor','golpe_alto':'alto','golpe_mas':'mas'}[k]],1.,1.05)
    elif k=='triple': [golpe(m,t+i*.7,AC[c],.75,1.1) for i,c in enumerate(('alto','menor','mas'))]
    elif k=='portazo': w=n(1.6); add(b,lp(rng.standard_normal(len(w)),900)*np.exp(-w*9)*1.6+np.sin(2*np.pi*52*w)*np.exp(-w*4.5),t,.8)
    elif k=='suspiro': w=n(.35); add(b,ruido(.35,700,3800)*np.sin(np.pi*w/.35)**1.5,t,.5)
    elif k=='batidora':
        w=n(d); r=np.minimum(1,w/.35)*np.minimum(1,(d-w)/.12); fr=np.cumsum(90+150*np.minimum(1,w/.5)+9*np.sin(2*np.pi*7*w))/SR; add(b,((2*(fr%1)-1)*.5+(2*((fr*2.01)%1)-1)*.3+ruido(d,300,5000)*1.6)*r,t,.42)
    elif k=='apagon': w=n(.7); fr=np.cumsum(230*np.exp(-w*4)+25)/SR; add(b,((2*(fr%1)-1)*.6)*np.exp(-w*3),t,.5); add(b,ruido(.12,800,6000)*np.exp(-n(.12)*50),t,.8)
    elif k=='vuelo': w=n(.55); fr=np.cumsum(500+700*np.sin(np.pi*w/.55))/SR; add(b,np.sin(2*np.pi*fr)*np.sin(np.pi*w/.55)*.5+ruido(.55,500,5000)*np.sin(np.pi*w/.55)**2,t,.4)
    elif k=='tapa': w=n(.25); add(b,np.sin(2*np.pi*210*w)*np.exp(-w*26)+ruido(.25,300,3500)*np.exp(-w*40)*1.5,t,.9)
    elif k=='toc': w=n(.16); [add(b,np.sin(2*np.pi*(190-60*w)*w)*np.exp(-w*34)*1.2+ruido(.16,300,2500)*np.exp(-w*60)*1.5,t+i*.26,1.1) for i in range(3)]
    elif k=='glup': w=n(.28); add(b,np.sin(2*np.pi*(420*w-620*w*w))*np.sin(np.pi*w/.28),t,.6)
    elif k=='boton': w=n(.09); add(b,np.sin(2*np.pi*900*w)*np.exp(-w*60)+ruido(.09,1500,6000)*np.exp(-w*90),t,.7)
    elif k=='plof': w=n(.35); add(b,np.sin(2*np.pi*(300*w-300*w*w))*np.exp(-w*12)+ruido(.35,200,1500)*np.exp(-w*14)*2,t,.7)
    elif k=='patada': w=n(.4); [add(b,np.sin(2*np.pi*(75*w-40*w*w))*np.exp(-w*11),t+q,1.) for q in(0,.22)]
    elif k=='barrido': w=n(.5); add(b,ruido(.5,400,7000)*np.sin(np.pi*w/.5)**2,t,.45)
    elif k=='magia': [add(b,caja(z,1.),t+i*.07,.14) for i,z in enumerate((72,76,79,84,88))]
    elif k=='trueno': w=n(2.4); add(b,lp(rng.standard_normal(len(w)),220)*np.exp(-w*1.6)*(1+.6*np.sin(2*np.pi*3.3*w))*np.minimum(1,w/.03)*3.2,t,.8)
    elif k=='lluvia': w=n(d); add(b,ruido(d,900,7000)*np.minimum(1,w/.4)*np.minimum(1,(d-w)/.4),t,.16)
    elif k=='cajon': w=n(.5); add(b,ruido(.5,120,1400)*np.sin(np.pi*w/.5)**.6*(1+.4*np.sin(2*np.pi*31*w)),t,.8)
    elif k=='timbre': [add(b,caja(z,1.2),t+i*.35,.25) for i,z in enumerate((76,72))]
def mezcla(ep,salida):
    N=int(SR*ep.T); M,FX,V=np.zeros(N),np.zeros(N),np.zeros(N)
    for e in ep.E['escenas']:
        if e.get('musica'): musica(M,e['musica'],e['_a'],e['_b'])
        for x in e.get('efectos',[]): efecto(FX,M,x[0],e['_a']+x[1],x[2] if len(x)>2 else 1.5)
        for l in e.get('lineas',[]):
            w=wave.open(l['_w']); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; add(V,x/np.sqrt((x**2)[abs(x)>.02].mean())*.16,l['_t'])
    if ep.E.get('cartela',{}).get('musica')=='suave':
        for i,z in enumerate((60,64,67,72,76,79,84)): add(M,piano(z,2.6),ep.fin+i*.16,.2)
        [add(M,strings(z,ep.T-ep.fin,.5,1.2,1500),ep.fin,.06) for z in(48,55,60,64)]
    else: z=min(1,ep.E.get('cartela',{}).get('dura',4.2)/4.2); golpe(M,ep.fin,(45,57,60,64,69),1.,1.2); golpe(M,ep.fin+.7*z,(44,56,60,63,68),1.,1.2); golpe(M,ep.fin+1.4*z,AC['fin'],2.5,1.4)
    n=int(1.4*SR); ir=rng.standard_normal((2,n))*np.exp(-np.arange(n)/SR*4.6); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); L=N+n; cv=lambda x,h:np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L)[:N]
    duck=1/(1+np.clip(lp(abs(V),4)*3,0,1)*2.4); o=np.array([V*1.3+.07*cv(V,ir[c])+(M*.8+.35*cv(M,ir[c]))*duck*.56+FX*.55+.18*cv(FX,ir[c]) for c in(0,1)]).T
    o=np.tanh(o*1.1); o[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
    with wave.open(salida,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o/abs(o).max()*.95*32767).astype('<i2').tobytes())
