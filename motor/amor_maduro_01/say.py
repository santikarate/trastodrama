import subprocess,wave
from glob import glob
from piper import PiperVoice, SynthesisConfig
T='/home/claude/tts/'
tts=lambda d: PiperVoice.load(glob(T+d+'/*.onnx')[0])
sh=tts('vits-piper-es_ES-sharvard-medium'); dv=tts('vits-piper-es_ES-davefx-medium')
# id, voz, speaker, speed, pitch, max s, texto
L=[('p1',sh,0,.74,.80,3.85,"Si alguien se opone a esta boda, que hable ahora..."),
('p2',sh,0,.9,.80,1.7,"o que se pudra para siempre."),
('g1',dv,None,.88,1.15,3.75,"¿Nadie, no? ¡Perfecto! ¡Continúe, continúe!"),
('t1',dv,None,.78,.84,1.3,"¡Detengan la boda!"),
('t2',dv,None,.95,.84,1.75,"¡Este plátano es un impostor!"),
('t3',dv,None,.8,.84,2.1,"El verdadero Plácido... ¡soy yo!"),
('g2',dv,None,.84,1.15,2.5,"¡Rosaura, te lo puedo explicar!"),
('l1',sh,1,.75,.86,1.1,"¡Imposible!"),
('l2',sh,1,.95,.86,2.65,"¡Si a ti te hice batido hace tres años!"),
('m1',sh,1,.8,1.14,.75,"¿¡Suegra!?"),
('m2',sh,1,.8,1.14,1.0,"Entonces..."),
('m3',sh,1,.78,1.14,2.7,"¿de quién es la semilla que llevo dentro?")]
for i,v,sp,s,p,mx,t in L:
    for _ in range(6):
        with wave.open(f'/tmp/{i}.wav','wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(speaker_id=sp,length_scale=1/s,noise_scale=.7,noise_w_scale=.8,normalize_audio=True))
        o=f'a/{i}.wav'
        f=f'rubberband=pitch={p}:formant=shifted,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=80,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-18dB:ratio=3,aresample=48000'
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'/tmp/{i}.wav','-af',f,'-ac','1',o],check=True)
        d=wave.open(o).getnframes()/48000
        if d<=mx: break
        s*=d/mx*1.02
    print(i,round(d,2),'max',mx,'speed',round(s,2))
