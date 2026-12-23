import sys; sys.path.insert(0,'/home/claude/trastodrama/motor'); import voz,os
os.makedirs('/home/claude/ves/a_piper',exist_ok=True); os.system('cp -n /home/claude/ves/a/*.wav /home/claude/ves/a_piper/')
P,G,T,L,M=(7,.95),(8,1.03),(6,1.0),(2,1.0),(1,1.0)
for i,(sid,tn),v,mx,t in [('p1',P,.85,3.9,'Si alguien se opone a esta boda, que hable ahora...'),('p2',P,.9,1.75,'O que se pudra para siempre.'),('g1',G,1.05,3.8,'¿Nadie, no? ¡Perfecto! ¡Continúe, continúe!'),('t1',T,.95,1.4,'¡Detened la boda!'),('t2',T,1.0,1.85,'¡Este plátano es un impostor!'),('t3',T,.95,2.2,'El verdadero Plácido... ¡soy yo!'),('g2',G,1.05,2.6,'¡Rosaura, te lo puedo explicar!'),('l1',L,.9,1.2,'¡Imposible!'),('l2',L,1.05,2.7,'¡Si a ti te hice batido hace tres años!'),('m1',M,1.0,.8,'¡¿Suegra?!'),('m2',M,.85,1.1,'Entonces...'),('m3',M,.9,2.9,'¿De quién es la semilla que llevo dentro?')]:
    voz.linea(t,sid,f'/home/claude/ves/a/{i}.wav',v,tn,maxs=mx)
