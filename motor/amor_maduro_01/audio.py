import numpy as np,wave
SR=48000; T=35.8; N=int(SR*T); rng=np.random.default_rng(1)
music=np.zeros(N);fx=np.zeros(N);vo=np.zeros(N)
def add(b,x,t,g=1): i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def env(n,a,r): e=np.ones(n);a=int(a*SR);r=int(r*SR); e[:a]=np.linspace(0,1,a); e[-r:]*=np.linspace(1,0,r)**1.5; return e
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
def sting(t,ch,d=1.0,g=1):
    for m in ch: add(music,strings(m,d,.01,d*.6,4200),t,.17*g)
    add(music,timp(min(ch)-12),t,.55*g); [add(music,piano(m-12),t,.13*g) for m in ch]
# processional (own tune)
mel=[(67,.75),(72,.75),(71,.4),(69,.4),(67,.75),(76,.75),(74,.75),(72,1.6)]; t=0.0
for m,d in mel: add(music,organ(m,d+.05),t,.085); t+=d
for i,c in enumerate(((48,60,64),(53,60,65),(55,59,65),(48,60,64))): [add(music,organ(m,1.58),i*1.54,.05) for m in c]
# nervous pizz under groom
for i,m in enumerate([60,63,60,66,60,63,67,66,60,63,60,68,67]): add(music,piano(m,.4)*np.exp(-np.arange(int(.4*SR))/SR*9),6.25+i*.29,.26)
# door bang
b=np.arange(int(1.6*SR))/SR; bang=lp(rng.standard_normal(len(b)),900)*np.exp(-b*9)*1.6+np.sin(2*np.pi*(52*b+12*(1-np.exp(-b*18))/18*3))*np.exp(-b*4.5)
add(fx,bang,10.1,.75); add(fx,bang,10.24,.35)
w=np.arange(int(2.2*SR))/SR; add(fx,bp(rng.standard_normal(len(w)),250,1400)*np.sin(np.pi*w/2.2)**2,10.2,.35)
sting(10.12,(48,55,60,63,66),2.0,1.1)
for i,c in enumerate(((51,58,63,66),(53,60,65,68),(54,60,66,72))):
    sting(12.3+.7*i,c,.75,1.15)
    g=np.arange(int(.35*SR))/SR; add(fx,bp(rng.standard_normal(len(g)),700+300*i,3800+500*i)*np.sin(np.pi*g/.35)**1.5,12.33+.7*i,.5)
# tension bed
def pad(t,d,ch,g=.05): [add(music,strings(m,d,.4,.5,1500),t,g) for m in ch]
pad(14.4,2.2,(48,55,60,63)); pad(16.4,2.4,(44,56,60,63)); sting(18.45,(43,55,59,62,65),.6,.9)
for i in range(10): add(music,piano(60+(i%3==2)*3+(i%4==3)*6,.35)*np.exp(-np.arange(int(.35*SR))/SR*9),18.9+i*.2,.2)
# moustache pop + slide whistle + plop
p=np.arange(int(.12*SR))/SR; add(fx,np.sin(2*np.pi*(500*p+3500*p*p))*np.exp(-p*25),20.5,.5)
p=np.arange(int(.85*SR))/SR; add(fx,np.sin(2*np.pi*(1500*p-620*p*p))*env(len(p),.03,.1),20.6,.13)
p=np.arange(int(.2*SR))/SR; add(fx,np.sin(2*np.pi*(180*p+600*p*p))*np.exp(-p*18),21.45,.7)
sting(22.05,(49,56,61,64,67),1.1,.9); pad(23.3,2.9,(45,57,60,64,66),.055)
sting(26.2,(50,57,62,65,68),.8,1)
# sad piano + strings
for i,(m,d) in enumerate([(69,.5),(72,.5),(76,.9),(74,.45),(72,.45),(71,.9),(69,.6)]): add(music,piano(m,2),27.15+sum(x[1] for x in [(69,.5),(72,.5),(76,.9),(74,.45),(72,.45),(71,.9),(69,.6)][:i]),.22)
pad(27.1,2.3,(45,57,60,64),.05); pad(29.2,2.3,(41,57,60,65),.055)
rr=np.arange(int(1.0*SR))/SR; add(fx,bp(rng.standard_normal(len(rr)),400,6000)*(rr**3),30.65,.35)
sting(31.6,(45,57,60,64,69),1.0,1.25); sting(32.35,(44,56,60,63,68),1.0,1.25); sting(33.1,(45,52,57,60,64,69,76),2.6,1.5)
VO=dict(p1=.4,p2=4.5,g1=6.25,t1=10.95,t2=14.65,t3=16.5,g2=18.9,l1=22.2,l2=23.45,m1=26.3,m2=27.5,m3=28.7)
if __name__=='__main__':
    for k,t in VO.items():
        w=wave.open(f'a/{k}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; x=x/np.sqrt((x**2)[abs(x)>.02].mean())*.16; add(vo,x,t)
    # reverb
    n=int(1.5*SR); ir=rng.standard_normal((2,n))*np.exp(-np.arange(n)/SR*4.2); ir/=np.sqrt((ir**2).sum(1,keepdims=True))
    cv=lambda x,h:np.fft.irfft(np.fft.rfft(x,N+n)*np.fft.rfft(h,N+n),N+n)[:N]
    e=lp(abs(vo),4)*3; duck=1/(1+np.clip(e,0,1)*2.2)
    out=[]
    for c in(0,1): out.append(vo*1.25+.10*cv(vo,ir[c])+(music*.8+.35*cv(music,ir[c]))*duck*.62+fx*.6+.2*cv(fx,ir[c]))
    o=np.tanh(np.array(out).T*1.15); o[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
    with wave.open('mix.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o/abs(o).max()*.95*32767).astype('<i2').tobytes())
