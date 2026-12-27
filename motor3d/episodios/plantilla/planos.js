// Ejemplo minimo: un objeto nuevo con cara y los tres tipos de sitio. Copialo para empezar un video.
import {V,mix,ease,eout,M,me,G,box,cyl,tor,conCara} from '../../kit.js';
import {S,F,BX,MX,MY,MZ,luz,camara,pon,abre,pers,acostado,cora,voz,lamp,actores,arranca} from '../../base.js';
import {persona} from '../../kit.js';
import TL from './tl.json';
const azul=M('#3f7fd6',.3);
const taza=conCara(c=>{me(cyl(.4,.34,.8,48),azul,c);me(cyl(.35,.35,.02,48),M('#5a2f1a',.4),c,[0,.395,0]);me(tor(.2,.05),azul,c,[.5,0,0])},{color:azul,cara:{ez:.36,mz:.38},brazos:[.38,.05,.03,.28]});
const Y=persona({ropa:M('#8fc3ee',.8)});
actores(taza,Y);
const mesa=G(S);me(box(6,.3,3,.05),M('#c98a4b',.6),mesa,[0,-.15,0]);me(box(8,6,.2,.02),M('#f2c9a0',.9),mesa,[0,2.5,-1.8]);
const PL={
 gancho(u,t,d){luz('alba',[0,4,1],7);abre(1);pers(0);const k=ease(u/d);pon(taza,.05,F+1.0,.35,.8,0,-.2+.4*k,0);taza.set({t,lid:.3-.2*k,brow:k,ang:-.4,smile:-.5});camara([.3,F+1.3,mix(4.6,2.6,k)],[.05,F+1.0,0],40)},
 cuarto(u,t,d){luz('alba',[0,5,-3],5);abre(0);pers(0);lamp.position.set(1.4,F+1.9,-4.4);lamp.intensity=1.2;acostado(Y);Y.set({t,lid:1});pon(taza,MX-.05,MY+.33,MZ+.05,.56,0,-.2,0);taza.set({t,amp:voz('t1',t),wide:1.2,lid:0,brow:1,ang:-.6,arms:[[.6,.5,.15],[.6,.5,.15]]});camara([.7,F+1.3,mix(-2.6,-3,u/d)],[MX-.05,F+1.1,MZ],42)},
 mesa(u,t,d){luz('dia',[0,0,0],5);const k=eout(u/d);pon(taza,mix(-.5,.2,k),.4+.06*Math.abs(Math.sin(t*9))*(u<1),0,1,0,.3,0);taza.set({t,smile:1,lid:.3,ang:-.2});camara([mix(-.6,.3,k),1.1,3.2],[.1,.5,0],42)}
};
arranca(TL,PL,{color:{t:'#ffd23f'},antes:n=>{mesa.visible=n=='mesa'}});
