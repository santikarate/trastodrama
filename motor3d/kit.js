import * as T from 'three'; import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export const V=(x,y,z)=>new T.Vector3(x,y,z), cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,k)=>a+(b-a)*k;
export const ease=x=>{x=cl(x);return x*x*(3-2*x)}, eout=x=>1-(1-cl(x))**3, ein=x=>cl(x)**2;
export const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
export const kf=(t,K,e=ease)=>{ if(t<=K[0][0])return K[0][1]; for(let i=1;i<K.length;i++) if(t<K[i][0]){const k=e((t-K[i-1][0])/(K[i][0]-K[i-1][0])),a=K[i-1][1],b=K[i][1];return Array.isArray(a)?a.map((q,j)=>mix(q,b[j],k)):mix(a,b,k)} return K[K.length-1][1]};
export const M=(c,r=.55,m=0,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
export function me(g,m,p,pos=[0,0,0],rot=[0,0,0],sc){const q=new T.Mesh(g,m);q.position.set(...pos);q.rotation.set(...rot);if(sc)q.scale.set(...(Array.isArray(sc)?sc:[sc,sc,sc]));q.castShadow=q.receiveShadow=true;p&&p.add(q);return q}
export const G=(p,pos=[0,0,0])=>{const g=new T.Group();g.position.set(...pos);p&&p.add(g);return g};
export const sph=(r=1,a=28,b=20)=>new T.SphereGeometry(r,a,b), box=(x,y,z,r=.03,s=3)=>new RoundedBoxGeometry(x,y,z,s,Math.min(r,x/2.01,y/2.01,z/2.01)), cyl=(a,b,h,s=32)=>new T.CylinderGeometry(a,b,h,s), caps=(r,h)=>new T.CapsuleGeometry(r,h,6,14), tor=(R,r,a=Math.PI*2)=>new T.TorusGeometry(R,r,12,40,a);
export function tex(w,h,f,rx=1,ry=1){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=4;return t}
const UP=V(0,1,0);
export class Limb{ // dos huesos con cinematica inversa
 constructor(p,r,l1,l2,m1,m2,end){this.l1=l1;this.l2=l2;this.a=me(caps(r,l1),m1,p);this.b=me(caps(r*.92,l2),m2||m1,p);this.e=end;end&&p.add(end)}
 set(s,t,bend){const d=t.clone().sub(s);let L=cl(d.length(),.02,(this.l1+this.l2)*.999);d.normalize();const e=s.clone().addScaledVector(d,L);const x=(this.l1**2-this.l2**2+L*L)/(2*L),h=Math.sqrt(Math.max(0,this.l1**2-x*x));const b=bend.clone().addScaledVector(d,-bend.dot(d)).normalize();const m=s.clone().addScaledVector(d,x).addScaledVector(b,h);
  for(const[q,u,v]of[[this.a,s,m],[this.b,m,e]]){q.position.copy(u).add(v).multiplyScalar(.5);q.quaternion.setFromUnitVectors(UP,v.clone().sub(u).normalize())}
  if(this.e){this.e.position.copy(e);this.e.quaternion.copy(this.b.quaternion)}return e}}
const W=M('#fbfbf6',.18),NEG=M('#0c0a12',.12),BR=M('#ffffff',.1,0,{emissive:'#ffffff',emissiveIntensity:.8});
export class Cara{ // ojos, cejas y boca comunes
 constructor(p,o){this.o=o;const g=this.g=G(p);this.E=[];for(const s of[-1,1]){const e=G(g,[s*o.ex,o.ey,o.ez]);me(sph(o.er),W,e,[0,0,0],[0,0,0],[1,1.12,.62]);const pu=G(e);me(sph(o.er*.56),M(o.iris||'#5a3418',.25),pu,[0,0,o.er*.42],[0,0,0],[1,1.05,.45]);me(sph(o.er*.33),NEG,pu,[0,0,o.er*.6],[0,0,0],[1,1.05,.35]);me(sph(o.er*.12),BR,pu,[-o.er*.16,o.er*.2,o.er*.7]);
   const lid=me(new T.SphereGeometry(o.er*1.09,28,14,0,Math.PI*2,0,Math.PI/2),o.lid,e,[0,0,0],[0,0,0],[1,1.12,.68]);const low=me(new T.SphereGeometry(o.er*1.08,28,14,0,Math.PI*2,Math.PI/2,Math.PI/2),o.lid,e,[0,0,0],[0,0,0],[1,1.12,.68]);
   const br=me(caps(o.er*.17,o.er*1.25),o.brow,g,[s*o.ex,o.ey+o.er*1.6,o.ez+o.er*.3],[0,0,Math.PI/2]);
   if(o.lash)for(let i=-1;i<2;i++)me(caps(o.er*.07,o.er*.42),NEG,lid,[s*o.er*.35+i*o.er*.4,o.er*.75-Math.abs(i)*o.er*.16+(i==s?-.0:0),o.er*.62],[.7,0,-i*.45]);
   this.E.push({e,pu,lid,low,br,s})}
  const b=this.b=G(g,[0,o.my,o.mz]);this.open=me(sph(1,28,18),M('#4a0a18',.6),b,[0,0,0],[0,0,0],[.1,.1,.03]);this.len=me(sph(1,20,14),M('#e2566a',.5),b);this.di=me(box(1,1,1,.2),W,b);
  this.arc=me(new T.TorusGeometry(o.mw*.8,o.mw*.12,10,30,Math.PI*.7),o.lip||M('#7a2430',.5),b)}
 set({t=0,amp=0,smile=.5,brow=0,ang=0,lid=.12,low=0,look=[0,0],wide=1,wink=0,ph=0}){const o=this.o,bl=((t+ph)%3.1)<.12&&wide<1.12?1:0;
  for(const q of this.E){let L=Math.max(lid,bl,wink&&q.s==wink?1:0);q.lid.rotation.x=mix(-1.25,.62,L);q.low.rotation.x=mix(1.25,-.25,Math.max(low,L>.95?.6:0));q.e.scale.setScalar(wide);q.pu.rotation.set(-look[1]*.5,look[0]*.55,0);q.br.position.y=o.ey+o.er*(1.55+brow*.55);q.br.rotation.z=Math.PI/2+q.s*ang*.6}
  const a=amp>.1?amp:0,w=o.mw*(1-.22*a),h=o.mw*(.1+.75*a);this.arc.visible=!a;this.open.visible=this.len.visible=this.di.visible=!!a;
  const s=smile>=0?1:-1;this.arc.rotation.z=s>0?Math.PI*1.15:Math.PI*.15;this.arc.scale.set(1,mix(.25,.9,Math.abs(smile)),1);this.arc.position.y=s*o.mw*.45*Math.abs(smile);
  if(a){this.open.scale.set(w,h,o.mw*.22);this.len.scale.set(w*.6,h*.42,o.mw*.16);this.len.position.set(0,-h*.5,o.mw*.12);this.di.scale.set(w*1.15,h*.24,o.mw*.12);this.di.position.set(0,h*.66,o.mw*.13)}}}
export function despertador(){const g=new T.Group(),c=G(g);const rojo=M('#e02a2f',.28,.1),oro=M('#f3b23c',.22,.75),cre=M('#fff3d6',.5);
 me(cyl(.5,.5,.3,56),rojo,c,[0,0,0],[Math.PI/2,0,0]);me(tor(.5,.055),oro,c,[0,0,.15]);me(tor(.5,.05),rojo,c,[0,0,-.15]);me(cyl(.46,.46,.02,56),cre,c,[0,0,.155],[Math.PI/2,0,0]);
 for(let i=0;i<12;i++){const a=i*Math.PI/6;me(box(.025,i%3?.05:.085,.012,.005),M('#33262b'),c,[Math.sin(a)*.4,Math.cos(a)*.4,.17],[0,0,-a])}
 const bell=[];for(const s of[-1,1]){const b=G(c,[s*.29,.5,0]);b.rotation.z=-s*.5;me(new T.SphereGeometry(.2,30,14,0,Math.PI*2,0,Math.PI/2),oro,b,[0,.03,0]);me(sph(.04),oro,b,[0,.24,0]);me(cyl(.03,.03,.12),oro,b,[0,-.02,0]);bell.push(b)}
 const ham=G(c,[0,.5,0]);me(cyl(.018,.018,.22),M('#8a8f98',.3,.8),ham,[0,.1,0]);me(cyl(.045,.045,.11),M('#8a8f98',.3,.8),ham,[0,.22,0],[0,0,Math.PI/2]);me(tor(.17,.022,Math.PI),oro,c,[0,.66,0]);
 for(const s of[-1,1])me(sph(.085),oro,c,[s*.3,-.52,.02],[0,0,0],[1.1,.8,1.4]);
 const nar=G(c,[0,-.03,.185]);const h1=me(box(.035,.2,.015,.01),NEG,nar,[0,0,0]),h2=me(box(.026,.27,.015,.01),NEG,nar);me(sph(.045),rojo,nar,[0,0,.02]);h1.geometry.translate(0,.1,0);h2.geometry.translate(0,.13,0);
 const ca=new Cara(c,{ex:.16,ey:.13,ez:.18,er:.125,my:-.22,mz:.18,mw:.13,lid:M('#ffe2b0',.5),brow:M('#7c1218',.5),iris:'#2f6d3c'});
 const L=[-1,1].map(s=>{const h=G(null);me(sph(.075),M('#fff',.5),h,[0,.03,0]);me(caps(.026,.05),M('#fff',.5),h,[s*-.06,.04,.02],[0,0,s*.9]);return new Limb(c,.033,.3,.3,rojo,rojo,h)});
 const ven=G(c);me(box(.36,.1,.015,.03),M('#f2dcc0',.8),ven,[-.24,.33,.178],[0,0,.7]);me(box(.36,.1,.015,.03),M('#f2dcc0',.8),ven,[-.24,.33,.182],[0,0,-.7]);ven.visible=false;
 return{g,c,set(o){const r=o.ring||0,t=o.t;ham.rotation.z=r*Math.sin(t*70)*.5;bell.forEach((b,i)=>b.position.y=.5+r*.02*Math.sin(t*70+i*2));c.position.set(r*.02*Math.sin(t*61),(o.dy||0)+r*.02*Math.cos(t*53),0);c.scale.set(1-(o.sq||0)*.5,1+(o.sq||0),1);h1.rotation.z=o.h1??-3.67;h2.rotation.z=o.h2??0;ca.set(o);ven.visible=!!o.venda;
  [-1,1].forEach((s,i)=>{const q=(o.arms||[[.62,-.35,.15],[.62,-.35,.15]])[i];L[i].set(V(s*.5,-.05,0),V(s*q[0],q[1],q[2]),V(s*.6,-1,-.2))})}}}
export function movil(){const g=new T.Group(),c=G(g);const oro=M('#ff9fbd',.2,.55),n=M('#17121f',.2,.2);me(box(.62,1.16,.09,.07,5),oro,c);me(box(.57,1.1,.02,.06,5),n,c,[0,0,.045]);
 const tx=tex(256,512,(x,w,h)=>{const a=x.createLinearGradient(0,0,w*.4,h);a.addColorStop(0,'#ff6fb0');a.addColorStop(.55,'#b45cff');a.addColorStop(1,'#4a5cff');x.fillStyle=a;x.fillRect(0,0,w,h);x.fillStyle='rgba(255,255,255,.95)';x.font='800 24px M';x.textAlign='center';x.fillText('7:05',w/2,58);x.fillStyle='rgba(255,255,255,.13)';for(let i=0;i<9;i++){x.beginPath();x.arc((i*83)%w,(i*131)%h,20+i*7,0,7);x.fill()}});
 const s=me(new T.PlaneGeometry(.53,1.05),new T.MeshStandardMaterial({color:'#000',emissive:'#fff',emissiveMap:tx,emissiveIntensity:.85,roughness:.25}),c,[0,0,.057]);
 const ca=new Cara(c,{ex:.125,ey:.13,ez:.06,er:.105,my:-.17,mz:.075,mw:.1,lid:M('#d987ff',.4),brow:M('#5b1f7a',.5),iris:'#2b6fd6',lash:1,lip:M('#ff2f6d',.25)});
 const L=[-1,1].map(s=>{const h=G(null);me(sph(.065),M('#fff',.5),h,[0,.03,0]);return new Limb(c,.027,.27,.27,oro,oro,h)});
 return{g,c,s,set(o){c.position.y=o.dy||0;c.scale.set(1-(o.sq||0)*.5,1+(o.sq||0),1);ca.set(o);[-1,1].forEach((s,i)=>{const q=(o.arms||[[.5,-.4,.12],[.5,-.4,.12]])[i];L[i].set(V(s*.31,0,0),V(s*q[0],q[1],q[2]),V(s*.7,-1,-.1))})}}}
export function persona(o={}){const g=new T.Group();const pi=M(o.piel||'#f0b48c',.6),ropa=o.ropa,pel=M(o.pelo||'#5a321c',.8),pant=o.pant||ropa;
 const to=G(g);me(caps(.215,.27),ropa,to,[0,.24,0],[0,0,0],[1.08+(o.gordo||0),1,.86+(o.gordo||0)]);me(sph(.2),pant,to,[0,.02,0],[0,0,0],[1.1+(o.gordo||0),.8,.9+(o.gordo||0)]);me(cyl(.07,.08,.12),pi,to,[0,.56,0]);
 if(o.corbata){me(box(.15,.3,.02,.03),M('#fff',.7),to,[0,.4,.155+(o.gordo||0)*.17],[-.3,0,0]);me(box(.065,.32,.025,.02),M(o.corbata,.5),to,[0,.35,.192+(o.gordo||0)*.2],[-.2,0,0])}
 if(o.botones)for(let i=0;i<3;i++)me(sph(.018),M('#fff',.4),to,[0,.12+i*.13,.19]);
 const h=G(to,[0,.86,0]);me(sph(.27,36,26),pi,h,[0,0,0],[0,0,0],[1,1.06,.95]);me(sph(.19),pi,h,[0,-.12,.04],[0,0,0],[1.15,.85,1]);me(sph(.062),M(o.nariz||'#e8926f',.55),h,[0,-.03,.285],[0,0,0],[1.05,.95,1]);for(const s of[-1,1])me(sph(.06),pi,h,[s*.27,-.02,0],[0,0,0],[.6,1,.9]);
 if(o.calvo){for(const s of[-1,1])me(sph(.1),pel,h,[s*.22,.02,-.09],[0,0,0],[.7,1.1,1.4]);me(caps(.035,.13),pel,h,[-.07,-.09,.275],[0,0,1.25]);me(caps(.035,.13),pel,h,[.07,-.09,.275],[0,0,-1.25])}
 else{me(new T.SphereGeometry(.285,30,16,0,Math.PI*2,0,1.5),pel,h,[0,.015,-.035],[-.72,0,0]);for(const[x,y,z,r,a]of o.largo?[[-.2,-.1,-.1,.15,0],[.2,-.1,-.1,.15,0],[0,-.1,-.17,.2,0],[-.1,.24,.13,.1,0],[.1,.24,.13,.1,0]]:[[-.14,.25,.1,.1,.5],[0,.29,.1,.11,0],[.14,.25,.1,.1,-.5],[.05,.34,-.05,.1,-.3],[-.1,.33,-.1,.09,.4],[.2,.22,-.08,.1,-.8]])me(sph(r),pel,h,[x,y,z],[.3,0,a],[.7,1.25,.8])}
 const ca=o.simple?null:new Cara(h,{ex:.1,ey:.065,ez:.205,er:.075,my:-.145,mz:.235+(o.calvo?.01:0),mw:.075,lid:M(o.parpado||'#e09f78',.6),brow:pel,iris:o.iris||'#4a7a3a'});
 if(o.simple){for(const s of[-1,1]){me(sph(.045),W,h,[s*.1,.06,.23],[0,0,0],[1,1.1,.6]);me(sph(.024),NEG,h,[s*.1,.06,.255])}me(caps(.012,.07),M('#7a2430'),h,[0,-.14,.26],[0,0,Math.PI/2])}
 const mano=()=>{const m=G(null);me(sph(.062),pi,m,[0,.03,0],[0,0,0],[.9,1.15,.75]);return m},pie=()=>{const m=G(null);me(sph(.1),M(o.zap||'#fff',.6),m,[0,.02,.06],[0,0,0],[.75,.6,1.35]);return m};
 const A=[-1,1].map(()=>new Limb(to,.066,.28,.27,ropa,ropa,mano())),P=o.sinPiernas?[]:[-1,1].map(()=>{const f=pie();const l=new Limb(g,.085,.38,.38,pant,pant,null);g.add(f);l.f=f;return l});
 return{g,to,h,ca,set(q){to.rotation.set(...(q.torso||[0,0,0]));h.rotation.set(...(q.head||[0,0,0]));ca&&ca.set(q);const H=q.hands||[[.42,-.02,.12],[.42,-.02,.12]];
  [-1,1].forEach((s,i)=>A[i].set(V(s*.25,.43,0),V(s*H[i][0],H[i][1],H[i][2]),V(s*.6,-.8,-.45)));
  const F=q.feet||[[.12,-.8,0],[.12,-.8,0]];P.forEach((l,i)=>{const s=i?1:-1;const e=l.set(V(s*.11,-.03,0),V(s*F[i][0],F[i][1]+.04,F[i][2]),V(0,0,1));l.f.position.copy(e);l.f.rotation.x=F[i][3]||0})}}}
// Convierte cualquier objeto en personaje: dibuja(c) crea sus piezas dentro del grupo c (centro en 0, alto aprox. 1, mirando a +z).
// o.cara: medidas de Cara (ez y mz = por delante de la superficie). o.brazos: [x del hombro, y, radio, largo de cada tramo] o null.
export function conCara(dibuja,o){const g=new T.Group(),c=G(g);dibuja(c);const ca=new Cara(c,{ex:.13,ey:.12,ez:.2,er:.11,my:-.15,mz:.22,mw:.11,lid:o.color,brow:M('#3a2030',.6),...o.cara});
 const b=o.brazos===null?null:o.brazos||[.4,0,.03,.28],L=b?[-1,1].map(s=>{const h=G(null);me(sph(b[2]*2.4),M('#fff',.5),h,[0,.03,0]);return new Limb(c,b[2],b[3],b[3],o.color,o.color,h)}):[];
 return{g,c,ca,set(q){c.position.y=q.dy||0;c.scale.set(1-(q.sq||0)*.5,1+(q.sq||0),1);ca.set(q);L.forEach((l,i)=>{const s=i?1:-1,a=(q.arms||[[b[0]+.18,b[1]-.35,.15],[b[0]+.18,b[1]-.35,.15]])[i];l.set(V(s*b[0],b[1],0),V(s*a[0],a[1],a[2]),V(s*.6,-1,-.2))})}}}
