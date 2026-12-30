"""Videos 3D de Trastodrama. Uso, desde motor3d/:  python3 hacer.py EPISODIO voces|fotos [segundos...]|video
Lee episodios/EPISODIO/guion.json (texto, tiempos, sonido) y planos.js (lo que se ve). Ver GUIA3D.md."""
import sys,os,json,wave,hashlib,subprocess,glob,time,re,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0,D+'/../motor'); SR=48000; FPS=30
def lee(f): w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
def voces(G,tmp):
    import voz; mal=[]
    for p in G['planos']:
        for l in p.get('lineas',[]):
            v=G['voces'][l['id'][0]]; f=f"{tmp}/{l['id']}_{hashlib.md5((l['texto']+json.dumps(v,sort_keys=True)).encode()).hexdigest()[:8]}.wav"; l['_f']=f
            if 'trozos' in l: # ritmo variable: [[texto, velocidad, pausa despues, subtitulo opcional], ...]
                y=[]; l['_c']=[]; n=0
                for q in l['trozos']:
                    g=f"{tmp}/{l['id']}_{hashlib.md5((q[0]+str(q[1])+json.dumps(v,sort_keys=True)).encode()).hexdigest()[:8]}.wav"
                    if not os.path.exists(g):
                        c,_=voz.linea(q[0],v['sid'],g,q[1],v.get('tono',1),v.get('fx',''))
                        if c<.9: mal.append((l['id'],q[0],round(c,2)))
                    x=lee(g); i=np.where(abs(x)>.012)[0]; x=x[max(0,i[0]-480):i[-1]+1440]; x=x/np.sqrt((x**2)[abs(x)>.02].mean())*.13; e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/240); x=x*e
                    l['_c'].append([n/SR,len(x)/SR,q[3] if len(q)>3 else q[0]]); z=np.zeros(int((q[2] if len(q)>2 else 0)*SR)); y+=[x,z]; n+=len(x)+len(z)
                f=l['_f']=f"{tmp}/{l['id']}_{hashlib.md5(json.dumps(l['trozos']).encode()).hexdigest()[:8]}_t.wav"; y=np.clip(np.concatenate(y),-1,1)
                with wave.open(f,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes())
            if not os.path.exists(f):
                q,_=voz.linea(l['texto'],v['sid'],f,v.get('vel',1),v.get('tono',1),v.get('fx',''))
                if q<.9: mal.append((l['id'],round(q,2)))
    if mal: print('REVISA (por debajo de 0.90; si solo es un numero escrito con cifras, vale):',mal)
def tiempos(G,ep):
    t=0;S=[];L=[]
    for p in G['planos']:
        a=t
        for l in p.get('lineas',[]):
            t+=l.get('espera',.1); x=lee(l['_f']); d=len(x)/SR; h=1600
            r=np.array([np.sqrt((x[max(0,i-300):i+h+300]**2).mean()) for i in range(0,len(x),h)]); r=np.minimum(1,r/np.percentile(r,92))
            q=dict(k=l['id'],t=round(t,3),d=round(d,3),x=l['texto'],a=[round(float(z),2) for z in r]); q.update({'sub':l['sub']} if 'sub' in l else {}); q.update({'c':[[round(t+c[0],3),round(c[1],3),c[2]] for c in l['_c']]} if '_c' in l else {}); L.append(q); t+=d
        t+=p.get('cola',.4); s=dict(n=p['n'],a=round(a,3),b=round(t,3),sitio=p['sitio']); s.update({'suby':p['suby']} if 'suby' in p else {}); S.append(s)
    TL=dict(S=S,L=L,T=round(t,3)); json.dump(TL,open(f'{ep}/tl.json','w'),ensure_ascii=False); return TL
def mezcla(G,TL,sal):
    import sonido as s; N=int(SR*TL['T']); M,F,O=np.zeros(N),np.zeros(N),np.zeros(N); LT={l['k']+(f'.{i}' if i else ''):c[0] for l in TL['L'] for i,c in enumerate(l.get('c') or [[l['t']]])}; w=lambda d:np.arange(int(d*SR))/SR
    def ef(k,t,d=1.5,g=1.):
        if k=='alarma': x=w(d); s.add(F,(np.sin(2*np.pi*2350*x)+.7*np.sin(2*np.pi*3130*x)+.4*np.sin(2*np.pi*5210*x))*(.35+.65*np.abs(np.sin(np.pi*24*x))**.5)*s.env(len(x),.01,.12)*.22,t,g)
        elif k=='caida': x=w(d); s.add(F,np.sin(2*np.pi*np.cumsum(1500-1050*(x/d))/SR)*s.env(len(x),.03,.05)*(1+.2*np.sin(2*np.pi*9*x)),t,.17*g)
        elif k=='ding': [s.add(F,s.caja(z,1.),t+i*.12,.28*g) for i,z in enumerate((79,84))]
        elif k=='motor': x=w(d); f=np.cumsum(55+45*x/d)/SR; s.add(F,(s.lp(2*(f%1)-1,420)+.4*s.ruido(d,100,900)[:len(x)])*s.env(len(x),.3,.5),t,.38*g)
        elif k=='tictac': [s.efecto(F,M,'boton',t+i*.7) for i in range(int(d/.7))]
        elif k=='arpegio': [s.add(M,s.piano(z,1.6),t+i*.11,.2*g) for i,z in enumerate((60,64,67,72,76))]
        else: s.efecto(F,M,k,t,d)
    for p,q in zip(G['planos'],TL['S']):
        a,b=q['a'],q['b']; m=p.get('musica')
        if m:
            m=[m] if isinstance(m,str) else m
            if 'cuerdas' in m: [s.add(M,s.strings(z,b-a+.3,1.2,.8,2200),a,.07) for z in(45,52,57,60,64)]; m=m[:1]
            s.musica(M,m[0],a+(m[1] if len(m)>1 else 0),a+m[2] if len(m)>2 and m[2] else b)
        for e in p.get('efectos',[]):
            t=e[1]
            if isinstance(t,str): z=re.match(r'(\w+(?:\.\d)?)([+-][\d.]+)?$',t); t=LT[z[1]]+float(z[2] or 0)
            else: t+=a
            ef(e[0],t,*e[2:])
        for l in p.get('lineas',[]): y=lee(l['_f']); s.add(O,y/np.sqrt((y**2)[abs(y)>.02].mean())*.16,LT[l['id']])
    n=int(1.1*SR); ir=s.rng.standard_normal((2,n))*np.exp(-np.arange(n)/SR*5.2); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); Q=N+n; cv=lambda x,h:np.fft.irfft(np.fft.rfft(x,Q)*np.fft.rfft(h,Q),Q)[:N]
    du=1/(1+np.clip(s.lp(abs(O),4)*3,0,1)*2.6); o=np.array([O*1.35+.05*cv(O,ir[c])+(M*.8+.3*cv(M,ir[c]))*du*.5+(F*.5+.14*cv(F,ir[c]))*(.45+.55*du) for c in(0,1)]).T
    o=np.tanh(o*1.1); o[-3000:]*=np.linspace(1,0,3000)[:,None]
    with wave.open(sal,'wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((o/abs(o).max()*.95*32767).astype('<i2').tobytes())
def sh(*a): subprocess.run(a,check=True)
if __name__=='__main__':
    n,modo=sys.argv[1:3]; ep=f'episodios/{n}'; tmp=f'/tmp/t3d_{n}'; os.makedirs(tmp,exist_ok=True)
    if not os.path.isdir('node_modules'): sh('npm','ci','--no-audit','--no-fund','--silent')
    G=json.load(open(ep+'/guion.json')); voces(G,tmp); TL=tiempos(G,ep); print('duracion',TL['T'],[(s['n'],round(s['a'],1)) for s in TL['S']])
    if modo=='voces': sys.exit()
    sh('npx','esbuild',ep+'/planos.js','--bundle','--loader:.json=json','--loader:.jpg=dataurl','--log-level=error',f'--outfile={tmp}/b.js')
    if modo=='fotos':
        T=sys.argv[3:] or [f"{s['a']+(s['b']-s['a'])*k:.2f}" for s in TL['S'] for k in(.15,.8)]; [os.remove(f) for f in glob.glob(tmp+'/f_*.jpg')]; c=8
        sh('node','rend.mjs',tmp,'fotos',*T); sh('ffmpeg','-v','error','-y','-framerate','1','-i',tmp+'/f_%03d.jpg','-vf',f'scale=240:-1,tile={c}x{-(-len(T)//c)}','-frames:v','1','/tmp/fotos3d.jpg'); print('/tmp/fotos3d.jpg',T)
    if modo=='video':
        t0=time.time(); N=int(TL['T']*FPS); h=hashlib.md5(open(tmp+'/b.js','rb').read()+open('rend.mjs','rb').read()).hexdigest()[:8]; Z=[(a,min(N,a+60)) for a in range(0,N,60)]; ps=[]; arch=lambda z:f'{tmp}/v_{h}_{z[0]:05d}.mp4'
        cola=[z for z in Z if not os.path.exists(arch(z))]; fallo=0
        while cola or ps:
            for p,z in ps[:]:
                if p.poll() is not None:
                    ps.remove((p,z))
                    if p.returncode: fallo+=1
                    else: os.replace(arch(z)+'.tmp.mp4',arch(z))
            if fallo: [p.kill() for p,_ in ps]; sys.exit('fallo al dibujar: mira el mensaje de arriba')
            if time.time()-t0>420 and cola: cola=[]; print('sin tiempo para mas en esta vuelta')
            while cola and len(ps)<4: z=cola.pop(0); ps.append((subprocess.Popen(['node','rend.mjs',tmp,'video',str(z[0]),str(z[1]),arch(z)+'.tmp.mp4']),z))
            time.sleep(.3)
        falta=[z for z in Z if not os.path.exists(arch(z))]
        if falta: print(f'FALTAN {len(falta)} de {len(Z)} trozos: ejecuta otra vez la misma orden y sigue donde estaba'); sys.exit(3)
        mezcla(G,TL,tmp+'/mix.wav'); open(tmp+'/l.txt','w').write(''.join(f"file '{arch(z)}'\n" for z in Z)); o=sys.argv[3]
        sh('ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',tmp+'/l.txt','-i',tmp+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{N/FPS:.3f}',o)
        r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets,width,height','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip(); print('ok',o,r,'esperados',N); assert r==f'1080,1920,{N}'
