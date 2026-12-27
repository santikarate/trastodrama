"""Veus: Supertonic 3 (sherpa-onnx). Diverses preses per frase; es queda la que millor entén el reconeixedor."""
import sherpa_onnx as s,numpy as np,os,re,subprocess,difflib,unicodedata,wave
MOD=os.environ.get('TRASTO_MODELOS',os.path.expanduser('~/modelos'))
BASE='https://github.com/k2-fsa/sherpa-onnx/releases/download/'
TTS='sherpa-onnx-supertonic-3-tts-int8-2026-05-11'; ASR='sherpa-onnx-whisper-small'
def baja():
    os.makedirs(MOD,exist_ok=True)
    for t,m in(('tts-models',TTS),('asr-models',ASR)):
        if not os.path.isdir(f'{MOD}/{m}'): subprocess.run(f'curl -fsSL {BASE}{t}/{m}.tar.bz2 | tar xj -C {MOD}',shell=True,check=True)
_T=_R=None
def motores():
    global _T,_R
    if _T: return
    baja(); d=f'{MOD}/{TTS}/'; w=f'{MOD}/{ASR}/small-'
    _T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(d+'duration_predictor.int8.onnx',d+'text_encoder.int8.onnx',d+'vector_estimator.int8.onnx',d+'vocoder.int8.onnx',d+'tts.json',d+'unicode_indexer.bin',d+'voice.bin'),num_threads=2)))
    _R=s.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='es',num_threads=2)
def norm(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn')
    for a,b in(('veintitres','23'),('veinticuatro','24'),('veinticinco','25'),('tres','3'),('dos','2'),('cinco','5'),('diez','10')): t=re.sub(rf'\b{a}\b',b,t)
    return ' '.join(re.sub('[^a-z0-9 ]',' ',t).split())
def oye(x,sr):
    y=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x); st=_R.create_stream(); st.accept_waveform(16000,np.r_[y,np.zeros(16000)].astype('f4')); _R.decode_stream(st); return st.result.text
def linea(texto,sid,salida,vel=1.0,tono=1.0,fx='',maxs=None,tomas=4):
    motores(); mejor=None
    for k in range(tomas+3):
        g=s.GenerationConfig(); g.sid=sid; g.num_steps=16; g.speed=vel; g.extra={'lang':'es'}
        a=_T.generate(texto,g); x=np.array(a.samples,'f4'); i=np.where(abs(x)>.012)[0]
        if len(i)==0: continue
        x=x[max(0,i[0]-400):i[-1]+1500]; d=len(x)/a.sample_rate
        if maxs and d>maxs: vel*=min(1.25,d/maxs*1.02); continue
        h=oye(x,a.sample_rate); q=difflib.SequenceMatcher(None,norm(h),norm(texto)).ratio()
        if not mejor or q>mejor[0]: mejor=(q,h,x,a.sample_rate)
        if q>.985 or k>=tomas-1: break
    q,h,x,sr=mejor; t=salida+'.tmp.wav'
    with wave.open(t,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x/abs(x).max()*.9,-1,1)*32767).astype('<i2').tobytes())
    f=([f'rubberband=pitch={tono}:formant=shifted'] if tono!=1 else [])+['highpass=70','equalizer=f=3200:t=q:w=1.2:g=2','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120']+([fx] if fx else [])+['aresample=48000']
    subprocess.run(['ffmpeg','-y','-v','error','-i',t,'-af',','.join(f),'-ac','1',salida],check=True)
    dur=wave.open(salida).getnframes()/48000; print(f'{q:.2f} {dur:.2f}s  {texto}  ->  {h}',flush=True); return q,dur
