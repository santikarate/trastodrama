import sys,json,os,wave,hashlib,numpy as np
sys.path.insert(0,'/tmp/trastodrama/motor');import voz
SR=48000
P=json.load(open('/tmp/trastodrama/motor/personajes.json'));Vz=dict(H=P['huevo']['voz'],L=P['leche']['voz'],N=dict(sid=int(os.environ.get('NS','2')),tono=.92,vel=.95,fx=''))
G=[('H1','¡Cariño, súbeme!',.95,.40),('L1','Primero dime quién es Harina.',.88,.50),('H2','¿Ahora?',.95,.40),('L2','Ahora.',.8,.95),('H3','¡Solo hicimos un bizcocho!',.98,.60),('L3','¿Un bizcocho...',.80,.35),('L4','sin mí?',.72,.85),('H4','Le pusimos... agua.',.80,.80),('L5','¿Agua?',.85,.55),('H5','¡Noooooo!',.7,1.5),('N1','Hola, guapo.',.78,.95),('L6','¡Te estoy viendo!',.92,1.25)]
def lee(f): w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
t=.25;TL=[];O=np.zeros(SR*60)
for k,x,v,p in G:
    z=Vz[k[0]];f=f"v/{hashlib.md5((x+str(v)+json.dumps(z)).encode()).hexdigest()[:8]}.wav"
    if not os.path.exists(f): voz.linea(x,z['sid'],f,v*z.get('vel',1),z.get('tono',1),z.get('fx','') or '')
    a=lee(f);i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-480):i[-1]+1440];a=a/np.sqrt((a**2)[abs(a)>.02].mean())*.13;e=np.minimum(1,np.minimum(np.arange(len(a)),np.arange(len(a))[::-1])/240);a=a*e;d=len(a)/SR
    h=2000;r=np.array([np.sqrt((a[max(0,j-300):j+h+300]**2).mean()) for j in range(0,len(a),h)]);r=np.minimum(1,r/np.percentile(r,92))
    TL.append(dict(k=k,t=round(t,3),d=round(d,3),x=x,a=[round(float(q),2) for q in r]));j=int(t*SR);O[j:j+len(a)]+=a;t+=d+p
json.dump(dict(T=round(t,2),L=TL),open('tl.json','w'),ensure_ascii=False);np.save('voz.npy',O[:int(t*SR)])
print(t,[(l['k'],l['t'],l['d']) for l in TL])
