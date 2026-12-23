import re,subprocess,wave,difflib,shutil,unicodedata,numpy as np,sherpa_onnx
src=open('say.py').read(); exec(src.split('# id, voz')[0])
from piper import SynthesisConfig
d='/tmp/asr/sherpa-onnx-whisper-small/'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'small-encoder.int8.onnx',decoder=d+'small-decoder.int8.onnx',tokens=d+'small-tokens.txt',language='es',num_threads=2)
def hear(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','apad=pad_dur=1','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4'); s=R.create_stream(); s.accept_waveform(16000,x); R.decode_stream(s); return s.result.text
n=lambda s:re.sub('[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('tres','3')) if unicodedata.category(c)!='Mn')).strip()
G=1.13;K=.88
J=[('g1',G,3.75,1.0,"¿Nadie, no? ¡Perfecto! ¡Continúe, continúe!"),('t1',K,1.3,.85,"¡Detened la boda!"),('t2',K,1.75,.9,"¡Este plátano es un impostor!"),('t3',K,2.1,.82,"El verdadero Plácido... ¡soy yo!"),('g2',G,2.5,.9,"¡Rosaura, te lo puedo explicar!"),('p2',.8,1.7,.9,"o que se pudra para siempre."),('m1',1.14,.75,.8,"¡Suegra!")]
for vn,V,sp in(('dv',dv,None),('sh',sh,0)):
    for i,p,mx,s0,t in J:
        if i in('p2','m1') and vn=='dv': continue
        spk=1 if i=='m1' else sp; best=None
        for k in range(7):
            s=s0*(1+.05*(k%3))
            with wave.open('/tmp/c.wav','wb') as w: V.synthesize_wav(t,w,syn_config=SynthesisConfig(speaker_id=spk,length_scale=1/s,noise_scale=.6,noise_w_scale=.7,normalize_audio=True))
            f=f'rubberband=pitch={p}:formant=shifted,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=80,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-18dB:ratio=3,aresample=48000'
            o=f'/tmp/c_{vn}_{i}_{k}.wav'; subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/c.wav','-af',f,'-ac','1',o],check=True)
            D=wave.open(o).getnframes()/48000
            if D>mx: continue
            h=hear(o); q=difflib.SequenceMatcher(None,n(h),n(t)).ratio()
            if not best or q>best[0]: best=(q,h,round(D,2),o)
        print(vn,i,best,flush=True)
