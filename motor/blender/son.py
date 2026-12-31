import sys,json,numpy as np,wave
sys.path.insert(0,'/tmp/trastodrama/motor');import sonido as s
SR=48000;TL=json.load(open('tl.json'));T=TL['T'];LL={l['k']:l for l in TL['L']};t0=lambda k:LL[k]['t'];t1=lambda k:LL[k]['t']+LL[k]['d'];N=int(SR*T);M,F=np.zeros(N),np.zeros(N);O=np.r_[np.load('voz.npy'),np.zeros(N)][:N]
ef=lambda k,t,d=1.5:s.efecto(F,M,k,max(0,t),d); w=lambda d:np.arange(int(d*SR))/SR
sl=t1('L2')+.16;ts=t0('H5')-.02;tp=t0('N1')-.55
s.musica(M,'accion',0,t0('L3')-.1); s.musica(M,'triste',t0('L3')-.05,t0('L5')-.15); s.musica(M,'accion',t0('L5')-.1,ts)
ef('golpe',.02);ef('golpe',t0('L1')-.08)
for t in np.arange(.2,t0('L3'),.87): x=w(.3);s.add(F,np.sin(2*np.pi*np.cumsum(330+90*np.sin(2*np.pi*3*x))/SR)*s.env(len(x),.05,.1)*.05,t)   # crujido
ef('barrido',sl-.03);ef('plof',sl+.08);ef('golpe_alto',t0('L5')-.12)
d=tp-ts;x=w(d);s.add(F,np.sin(2*np.pi*np.cumsum(1500-1150*x/d)/SR)*s.env(len(x),.03,.05)*(1+.2*np.sin(2*np.pi*9*x)),ts,.15);ef('vuelo',ts)
ef('portazo',tp);x=w(1.3);s.add(F,s.ruido(1.3,200,3200)[:len(x)]*np.exp(-x*3.2),tp,1.0)
N_=[60,63,67,70,67,63];[s.add(M,s.piano(z,1.2),tp+.35+i*.24,.24) for i,z in enumerate(N_*2) if tp+.35+i*.24<t0('L6')-.1]
[s.add(M,s.pizz(z,.5),tp+.35+i*.48,.4) for i,z in enumerate((36,43,36,43)) if tp+.35+i*.48<t0('L6')-.1]
ef('golpe_mas',t0('L6')-.05);ef('glup',t1('L6')+.12);ef('plof',t1('L6')+.5)
du=1/(1+np.clip(s.lp(abs(O),4)*3,0,1)*2);o=np.tanh((O*1.5+M*.55*du+F*.45*(.5+.5*du))*1.15);o[-1200:]*=np.linspace(1,0,1200)
with wave.open('a.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((o/abs(o).max()*.95*32767).astype('<i2').tobytes())
