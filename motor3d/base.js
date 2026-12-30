// Decorados, luces, camara y acabado comunes a todos los videos 3D. Ver GUIA3D.md
import * as T from 'three'; import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {V,cl,mix,ease,eout,ein,back,kf,M,me,G,sph,box,cyl,caps,tor,tex,persona} from './kit.js';
const W=1080,H=1920,FPS=30,q=new URLSearchParams(location.search),RS=+(q.get('rs')||1);
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W*RS,H*RS,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=.92;
const S=new T.Scene(),cam=new T.PerspectiveCamera(45,W/H,.05,160);S.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.35;
const hemi=new T.HemisphereLight('#fff','#a88',1);S.add(hemi);const sol=new T.DirectionalLight('#fff',3);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);sol.shadow.bias=-.0006;sol.shadow.normalBias=.02;S.add(sol,sol.target);
const lamp=new T.PointLight('#ffb35c',0,9,1.6),glow=new T.PointLight('#ff7ad0',0,5,1.6);S.add(lamp,glow);
const cielo=(...c)=>tex(8,512,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);c.forEach((q,i)=>g.addColorStop(i/(c.length-1),q));x.fillStyle=g;x.fillRect(0,0,w,h)});
const LUZ={
 alba:{bg:cielo('#3b57b8','#8a7fd6','#ff9f8a','#ffd08a'),h:['#ffcdb8','#6a4a78',.72],s:['#ffc080',3.1,[5,9,9]],env:.28,win:.35},
 dia:{bg:cielo('#3f9be8','#8fd0f7','#e9f6ff'),h:['#e8f4ff','#9a8a78',0.8],s:['#fff0d2',3.0,[6,11,9]],env:.3,win:.1},
 noche:{bg:cielo('#0b1033','#27296b','#6a3f8f'),h:['#7f8cff','#2a1c40',.62],s:['#8fa0ff',.8,[-5,9,8]],env:.14,win:1.5},
 ocaso:{bg:cielo('#141a4d','#533a96','#e0608a','#ffa466'),h:['#a99aff','#4a2a50',.75],s:['#ff9a86',1.15,[-6,7,9]],env:.2,win:1.5},
 ofi:{bg:cielo('#bfe3e0','#dff1ee'),h:['#e4f6ff','#7a8a90',.72],s:['#fff0d0',2.2,[6,9,7]],env:.26,win:0}};
// ---------- ciudad
const C=G(S),wx=2.6,ys=[2.05,5.2,8.35,11.5],ww=.85,wh=.85;
const brick=tex(256,256,(x,w,h)=>{x.fillStyle='#e9a07c';x.fillRect(0,0,w,h);for(let r=0;r<8;r++)for(let c=-1;c<5;c++){x.fillStyle=['#e79a75','#eba782','#e2936e','#efae8a'][(r*3+c*7+20)%4];x.fillRect(c*64+(r%2)*32+2,r*32+2,60,28)}},.42,.42);
const sh=new T.Shape();sh.moveTo(-6.6,0);sh.lineTo(6.6,0);sh.lineTo(6.6,13.6);sh.lineTo(-6.6,13.6);sh.closePath();const WINS=[];
for(let i=-2;i<3;i++)ys.forEach((y,j)=>{const h=new T.Path(),x=i*wx;h.moveTo(x-ww,y-wh);h.lineTo(x+ww,y-wh);h.lineTo(x+ww,y+wh);h.lineTo(x-ww,y+wh);h.closePath();sh.holes.push(h);WINS.push([x,y,i==0&&j==1])});
const muro=me(new T.ExtrudeGeometry(sh,{depth:.3,bevelEnabled:false}),M('#fff',.85,0,{map:brick}),C,[0,0,-.3]);const marco=M('#fdf3e4',.5),alf=M('#d8e6e2',.6);
const NADA=new T.MeshBasicMaterial({visible:false}),luzWin=M('#51618c',.8,0,{emissive:'#ffab4d',emissiveIntensity:1,side:2}),fuera=G(C);const vecinos=G(C);
for(const[x,y,p]of WINS){for(const s of[-1,1]){me(box(.12,1.9,.14),marco,C,[x+s*(ww+.03),y,.03]);me(box(1.94,.12,.14),marco,C,[x,y+s*(wh+.03),.03])}me(box(2.1,.1,.42),alf,C,[x,y-wh-.06,.14]);
 if(!p){{const nb=me(new T.BoxGeometry(1.8,1.8,1.1),[luzWin,luzWin,luzWin,luzWin,NADA,luzWin],fuera,[x,y,-.86]);nb.castShadow=false;const cm=M(['#f4e3c8','#e9b7a8','#bcd9d2'][Math.abs(Math.round(x+y))%3],.9);for(const s of[-1,1])for(let q=0;q<3;q++)me(caps(.085,1.5),cm,fuera,[x+s*(.79-q*.13),y,-.36],[0,0,s*q*.035]);me(cyl(.02,.02,1.7),marco,fuera,[x,y+.78,-.36],[0,0,Math.PI/2])}const n=(x*3+y*7|0);if(y>3||1){me(box(1.72,.5,.1),M(['#5b8dc9','#c95b7e','#5bb08a','#c9a35b'][(n&3)],.8),fuera,[x,y-.75,-.45])}}}
me(box(13.6,.5,.6,.08),marco,C,[0,13.7,-.05]);for(let k=0;k<3;k++)me(box(13.2,.14,.16),marco,C,[0,ys[k]+1.57,.02]);
me(box(60,.3,4.2,.05),M('#cfc3c9',.9),C,[0,-.15,1.9]);me(box(60,.2,.25,.05),M('#efe6e6',.8),C,[0,-.08,4.05]);const calz=me(new T.PlaneGeometry(60,40),M('#5a5670',.95),C,[0,-.22,24],[-Math.PI/2,0,0]);for(let i=-8;i<9;i++)me(box(1.5,.02,.16,.01),M('#fff3d0',.8),C,[i*3,-.2,7.6]);
for(const s of[-1,1])for(let k=0;k<3;k++){const h=9+((k*5+s*2+9)%4)*2.2;me(box(5.4,h,4,.1),M(['#8fa6d6','#d69a9a','#9fc4b0'][(k+(s>0?1:0))%3],.9),C,[s*(9.7+k*5.7),h/2,-2.4]);for(let a=0;a<4;a++)for(let b=0;b<3;b++)me(box(.7,.9,.06),luzWin,C,[s*(9.7+k*5.7)+(b-1)*1.6,1.8+a*2.1,-.38])}
const hoja=[M('#4f9d55',.85),M('#5fb35f',.85),M('#3f8a50',.85)];const rnd=i=>{const x=Math.sin(i*127.1+3.7)*43758.5;return x-Math.floor(x)};
for(let i=0;i<64;i++)me(sph(.3+.16*rnd(i),14,10),hoja[i%3],C,[-6.2+i*.197,.3+.2*rnd(i+90),.62+.5*rnd(i+50)],[0,0,0],[1,.95,1]);me(box(12.9,.32,1.3,.05),marco,C,[0,.12,.85]);
for(let i=0;i<30;i++)me(sph(.06,8,6),M(['#ff7d9c','#fff','#ffd35c'][i%3],.6),C,[-6+i*.41,.75+.12*rnd(i),.95+.4*rnd(i+7)]);
const arbol=(x,z)=>{const a=G(C,[x,0,z]);me(cyl(.12,.17,2.2),M('#7a4b32',.9),a,[0,1.1,0]);for(let i=0;i<7;i++)me(sph(.75,16,12),hoja[i%3],a,[Math.cos(i*2.4)*.6,2.6+.45*(i%3),Math.sin(i*2.4)*.5])};arbol(-4.6,3.1);arbol(5.1,3.1);
// ventana principal y habitacion
const persiana=me(box(1.7,1.7,.06,.01),M('#fff',.7,0,{map:tex(64,256,(x,w,h)=>{x.fillStyle='#e8f1ee';x.fillRect(0,0,w,h);for(let i=0;i<10;i++){x.fillStyle='#a9bdb8';x.fillRect(0,i*25.6,w,4)}})}),C,[0,ys[1],-.12]);
const hoj=[-1,1].map(s=>{const g=G(C,[s*ww,ys[1],-.02]);const f=M('#fdf3e4',.5);for(const k of[0,1]){me(box(.06,1.66,.05),f,g,[-s*(.03+k*.76),0,0]);me(box(.8,.06,.05),f,g,[-s*.41,(k-.5)*1.62,0])}me(new T.PlaneGeometry(.74,1.58),new T.MeshStandardMaterial({color:'#cfeaff',transparent:true,opacity:.28,roughness:.05,side:2}),g,[-s*.41,0,0]);g.s=s;return g});
const F=3.6,A=G(C),pared=M('#fff',.9,0,{map:tex(256,256,(x,w,h)=>{x.fillStyle='#4d8f97';x.fillRect(0,0,w,h);x.fillStyle='#589ca3';for(let i=0;i<4;i++)x.fillRect(i*64,0,32,h);x.fillStyle='#79b9ba';for(let i=0;i<4;i++)for(let j=0;j<4;j++){x.beginPath();x.arc(i*64+48,j*64+(i%2)*32+16,5,0,7);x.fill()}},1.6,1.3)});
const mad=M('#b9794a',.6),mad2=M('#8a5232',.6);me(box(3.6,.1,5.2,.01),M('#fff',.55,0,{map:tex(256,256,(x,w,h)=>{for(let i=0;i<8;i++){x.fillStyle=['#c98d5b','#bf8250','#d09764','#b97b4a'][i%4];x.fillRect(i*32,0,31,h);x.fillStyle='#8f5a34';x.fillRect(i*32+31,0,1,h);x.fillRect(i*32,(i*77)%256,32,2)}},1.6,2)}),A,[0,F-.05,-2.6]);
me(new T.PlaneGeometry(3.6,3.4),pared,A,[0,F+1.65,-5.1]);me(new T.PlaneGeometry(5.2,3.4),pared,A,[-1.75,F+1.65,-2.6],[0,Math.PI/2,0]);me(new T.PlaneGeometry(5.2,3.4),pared,A,[1.75,F+1.65,-2.6],[0,-Math.PI/2,0]);const techo=me(new T.PlaneGeometry(3.6,5.2),M('#f4ead8',.9),A,[0,F+3.3,-2.6],[Math.PI/2,0,0]);techo.castShadow=false;
me(box(3.5,.16,.05),marco,A,[0,F+.08,-5.05]);me(cyl(.95,.95,.03,48),M('#f2b04e',.95),A,[.35,F+.02,-1.7]);me(cyl(.72,.72,.035,48),M('#e9785a',.95),A,[.35,F+.022,-1.7]);
const BX=-.42;me(box(1.75,1.35,.16,.1),mad,A,[BX,F+.7,-4.98]);me(box(1.65,.34,2.5,.06),mad2,A,[BX,F+.25,-3.75]);me(box(1.56,.26,2.42,.1),M('#fff6ea',.9),A,[BX,F+.5,-3.75]);me(box(1.0,.26,.5,.12),M('#ffffff',.9),A,[BX,F+.76,-4.62],[-.35,0,0]);
const manta=G(A,[BX,F+.62,-3.35]);const mm=M('#fff',.9,0,{map:tex(128,128,(x,w,h)=>{x.fillStyle='#e8604c';x.fillRect(0,0,w,h);x.fillStyle='#f3835f';x.fillRect(0,0,64,64);x.fillRect(64,64,64,64);x.fillStyle='#ffd27d';x.fillRect(30,0,4,h);x.fillRect(94,0,4,h);x.fillRect(0,30,w,4);x.fillRect(0,94,w,4)},2,2)});me(box(1.68,.2,1.72,.09),mm,manta);me(box(1.72,.36,1.66,.06),mm,manta,[0,-.14,.02]);const bulto=me(sph(1),mm,manta,[0,.08,0],[0,0,0],[.42,.2,.95]);me(box(1.7,.09,.22,.04),M('#fff',.9),manta,[0,.09,-.8]);
const MX=.98,MZ=-4.5,MY=F+.78;me(box(.72,.72,.62,.04),mad,A,[MX,F+.38,MZ]);me(box(.8,.06,.7,.02),mad2,A,[MX,MY-.03,MZ]);for(const y of[.25,.55]){me(box(.6,.24,.03,.02),mad2,A,[MX,F+y,MZ+.32]);me(sph(.035),M('#f3b23c',.3,.7),A,[MX,F+y,MZ+.36])}
const lam=G(A,[1.52,F+1.95,-4.95]);me(cyl(.12,.24,.26,24),M('#ffe6b0',.8,0,{emissive:'#ffb45a',emissiveIntensity:.7}),lam);
const cartel=me(new T.PlaneGeometry(.8,1.0),M('#fff',.8,0,{map:tex(320,400,(x,w,h)=>{x.fillStyle='#ffdf8e';x.fillRect(0,0,w,h);x.fillStyle='#e8604c';x.beginPath();x.arc(160,165,95,0,7);x.fill();x.fillStyle='#2c4a63';x.fillRect(0,250,w,150);x.fillStyle='#fff';x.font='900 46px M';x.textAlign='center';x.fillText('HOY SÍ',160,325)})}),A,[-.42,F+2.15,-5.06]);
// ---------- autobus
const bus=G(C,[0,0,6.2]);{const r=M('#f7b733',.35,.1),az=M('#bfe6f5',.1,.1,{emissive:'#6fa9c4',emissiveIntensity:.25});me(box(7,2.5,2.1,.28),r,bus,[0,1.65,0]);me(box(7.04,.22,2.14,.05),M('#fff',.4),bus,[0,1.05,0]);for(let i=0;i<4;i++)me(box(1.15,.95,.06,.08),az,bus,[-2.65+i*1.35,2.05,1.04]);for(let i=0;i<4;i++)me(box(1.15,.95,.06,.08),az,bus,[-2.75+i*1.35,2.05,-1.04]);me(box(.95,1.9,.08,.05),M('#3b3550',.6),bus,[2.75,1.5,-1.04]);me(box(.95,1.9,.08,.05),az,bus,[2.75,1.5,1.04]);me(box(.06,1.1,1.8,.05),az,bus,[-3.5,2.0,0]);
 bus.r=[];for(const x of[-2.2,2.0])for(const z of[-.95,.95]){const w=G(bus,[x,.45,z]);me(cyl(.46,.46,.26,30),M('#2a2633',.8),w,[0,0,0],[Math.PI/2,0,0]);me(cyl(.22,.22,.3,20),M('#ddd',.4,.4),w,[0,0,0],[Math.PI/2,0,0]);me(box(.3,.07,.32),M('#888',.5),w);bus.r.push(w)}
 me(new T.PlaneGeometry(1.9,.32),M('#111',.6,0,{emissive:'#fff',emissiveMap:tex(380,64,(x,w,h)=>{x.fillStyle='#111';x.fillRect(0,0,w,h);x.fillStyle='#ffb52e';x.font='800 42px M';x.textAlign='center';x.fillText('7  OFICINAS',w/2,47)})}),bus,[-.2,2.74,-1.07],[0,Math.PI,0]);
 me(new T.PlaneGeometry(1.9,.32),M('#111',.6,0,{emissive:'#fff',emissiveMap:tex(380,64,(x,w,h)=>{x.fillStyle='#111';x.fillRect(0,0,w,h);x.fillStyle='#ffb52e';x.font='800 42px M';x.textAlign='center';x.fillText('7  OFICINAS',w/2,47)})}),bus,[-.2,2.74,1.07])}
// ---------- oficina
const O=G(S,[100,0,0]);const wo=M('#7fb8b2',.9),mesaM=M('#f0d9b5',.6),gr=M('#4a5568',.6);me(new T.PlaneGeometry(30,30),M('#fff',.7,0,{map:tex(128,128,(x,w,h)=>{x.fillStyle='#c9d6d3';x.fillRect(0,0,w,h);x.fillStyle='#bccbc8';x.fillRect(0,0,64,64);x.fillRect(64,64,64,64)},15,15)}),O,[0,0,0],[-Math.PI/2,0,0]);me(new T.PlaneGeometry(30,9),wo,O,[0,4.5,-10]);
for(let i=-2;i<3;i++)if(i){me(box(2,3,.08),marco,O,[i*2.7,3.3,-9.95]);me(new T.PlaneGeometry(1.8,2.8),M('#cfeeff',.2,0,{emissive:'#9fdcff',emissiveIntensity:.8}),O,[i*2.7,3.3,-9.9])}
const rel=G(O,[0,4.1,-9.8]);me(cyl(1.15,1.15,.16,56),M('#e8604c',.4),rel,[0,0,0],[Math.PI/2,0,0]);me(cyl(1.0,1.0,.17,56),M('#fffaf0',.6),rel,[0,0,.02],[Math.PI/2,0,0]);for(let i=0;i<12;i++){const a=i*Math.PI/6;me(box(.06,.18,.03),gr,rel,[Math.sin(a)*.82,Math.cos(a)*.82,.12],[0,0,-a])}const rh=me(box(.1,.55,.03),gr,rel,[0,0,.14]),rm=me(box(.07,.8,.03),gr,rel,[0,0,.17]);rh.geometry.translate(0,.22,0);rm.geometry.translate(0,.34,0);
const puesto=(x,z)=>{const g=G(O,[x,0,z]);me(box(1.25,.06,.62),mesaM,g,[0,.78,.42]);for(const s of[-1,1])me(box(.06,.76,.5),gr,g,[s*.55,.39,.42]);me(box(.56,.4,.05,.02),gr,g,[.0,1.0,.62]);me(box(.08,.14,.05),gr,g,[0,.84,.6]);me(box(.5,.62,.1,.08),M('#3f7f93',.8),g,[0,.86,-.38]);me(box(.5,.1,.48,.05),M('#3f7f93',.8),g,[0,.5,-.12]);me(cyl(.03,.03,.46),gr,g,[0,.25,-.12]);return g};
const COL=['#7d9bd1','#d18f7d','#8fbf8a','#c7a1d6','#e0c069','#6fb7b7'],PEL=['#3a2618','#d9a441','#7a3b20','#222','#a04a2a','#ddd'],PI=['#f0b48c','#c98a5e','#8a5a3c','#f3c6a2'];const TR=[];
for(let r=0;r<5;r++)for(let c=-2;c<3;c++){if(r==0&&c==0)continue;const x=c*1.55,z=-r*1.75;puesto(x,z);const i=TR.length;const p=persona({ropa:M(COL[i%6],.8),pelo:PEL[(i*5+1)%6],piel:PI[(i*3)%4],largo:i%2,simple:r>1,sinPiernas:1,corbata:i%3?null:'#c33'});O.add(p.g);p.g.position.set(x,.58,z-.1);TR.push(p);p.px=x;p.pz=z}
puesto(0,0);const placa=me(box(.4,.16,.05,.02),M('#fff',.6,0,{map:tex(200,80,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#e8604c';x.font='900 44px M';x.textAlign='center';x.fillText('PACO',100,56)})}),O,[-.38,.89,.68]);
// ---------- actores
const cor=[];{const s=new T.Shape();s.moveTo(0,-.5);s.bezierCurveTo(-.9,.1,-.5,.75,0,.35);s.bezierCurveTo(.5,.75,.9,.1,0,-.5);const g=new T.ExtrudeGeometry(s,{depth:.16,bevelSize:.06,bevelThickness:.06,bevelSegments:3});const m=M('#ff3f74',.3,0,{emissive:'#ff2060',emissiveIntensity:.35});for(let i=0;i<16;i++)cor.push(me(g,m,S))}
const hojas=[];for(let i=0;i<34;i++)hojas.push(me(sph(.055,8,6),hoja[i%3],S,[0,0,0],[0,0,0],[1,.3,1.6]));
// ---------- planos
let TL;const Ls={},Ss={};
const voz=(k,t)=>{const l=Ls[k],i=(t-l.t)*30;if(i<0||i>=l.a.length)return 0;const a=j=>l.a[cl(j,0,l.a.length-1)];const j=i|0;return .25*a(j-1)+.5*a(j)+.25*a(j+1)};
let BG;
function luz(n,foco=[0,3,0],ra=7,k={}){const L=LUZ[n];BG=L.bg;S.background=L.bg;hemi.color.set(L.h[0]);hemi.groundColor.set(L.h[1]);hemi.intensity=L.h[2]*(k.h??1);sol.color.set(k.c||L.s[0]);sol.intensity=L.s[1]*(k.s??1);sol.target.position.set(...foco);sol.position.set(foco[0]+L.s[2][0]*1.6,foco[1]+L.s[2][1]*1.6,foco[2]+L.s[2][2]*1.6);sol.target.updateMatrixWorld();const c=sol.shadow.camera;c.left=c.bottom=-ra;c.right=c.top=ra;c.near=.5;c.far=45;c.updateProjectionMatrix();S.environmentIntensity=L.env;luzWin.emissiveIntensity=L.win;lamp.intensity=0;glow.intensity=0}
let ftime=0;const camara=(p,l,f=42,am=1)=>{const t=ftime;cam.position.set(p[0]+am*.02*Math.sin(t*1.7),p[1]+am*.02*Math.sin(t*2.3+1),p[2]);cam.fov=f;cam.up.set(0,1,0);cam.lookAt(l[0]+am*.015*Math.sin(t*1.3+2),l[1]+am*.015*Math.sin(t*1.9),l[2]);cam.updateProjectionMatrix()};
const pon=(o,x,y,z,s=1,rx=0,ry=0,rz=0)=>{o.g.visible=true;o.g.position.set(x,y,z);o.g.scale.setScalar(s);o.g.rotation.set(rx,ry,rz)};
const abre=k=>hoj.forEach(g=>g.rotation.y=g.s*k*1.9),pers=k=>{persiana.visible=k>.01;persiana.scale.y=Math.max(.01,k);persiana.position.y=ys[1]+.85*(1-k)};
const plof=(u,x,y,z)=>hojas.forEach((h,i)=>{h.visible=u>0&&u<1.3;if(!h.visible)return;const a=i*2.4,v=1.2+1.5*rnd(i);h.position.set(x+Math.cos(a)*v*.7*u,y+(2.2+2*rnd(i+9))*u-4.2*u*u,z+Math.abs(Math.sin(a))*v*.6*u+.2);h.rotation.set(u*7+i,u*5,i)});
const acostado=(Y,o={})=>{pon(Y,BX,F+.86,-4.1,1,-Math.PI/2+.42+(o.up||0),0,0);bulto.visible=true};
function cora(u,x,y,z,s){cor.forEach((h,i)=>{const a=((u*.55+i*.137)%1.0),on=u>i*.06&&u>0;h.visible=on;if(!on)return;const w=i*2.4;h.position.set(x+Math.cos(w)*s*5*(.6+a*.8),y+a*s*9-.1,z+Math.sin(w)*s*2.6);h.scale.setScalar(Math.max(.001,s*Math.sin(Math.PI*a)*(1+.3*rnd(i))));h.rotation.set(0,Math.sin(u*3+i)*.6,.25*Math.sin(u*2+i))})}
// ---------- subtitulos y acabado
const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.append(cv);const x2=cv.getContext('2d'),lo=document.createElement('canvas');lo.width=W/6;lo.height=H/6;const xl=lo.getContext('2d');
export function letra(s,y,sz,col,st=.16,al=1,esc=1){x2.save();x2.globalAlpha=al;x2.translate(W/2,y);x2.scale(esc,esc);x2.font=`900 ${sz}px M`;x2.textAlign='center';x2.lineJoin='round';x2.shadowColor='rgba(0,0,0,.45)';x2.shadowBlur=14;x2.shadowOffsetY=5;x2.strokeStyle='#1c0814';x2.lineWidth=sz*st*2;x2.strokeText(s,0,0);x2.shadowColor='transparent';x2.fillStyle=col;x2.fillText(s,0,0);x2.restore()}
const SUB=[],AC=[];export const actores=(...a)=>a.forEach(q=>{AC.push(q);S.add(q.g)});
export function arranca(tl,PL,o={}){TL=tl;TL.L.forEach(l=>Ls[l.k]=l);TL.S.forEach(s=>Ss[s.n]=s);const color=o.color||{};
for(const l of TL.L.flatMap(l=>l.c?l.c.map(c=>({k:l.k,t:c[0],d:c[1],x:c[2]})):[l])){const ws=(l.sub||l.x).split(' ');const g=[];let c=[];ws.forEach((w,i)=>{c.push(w);const s=c.join(' ');if(/[,.!?]$/.test(w)||s.length>=10||c.length==3){g.push(s);c=[]}});if(c.length)g.push(c.join(' '));const n=g.reduce((a,s)=>a+s.length+2,0);let a=l.t;g.forEach((s,i)=>{const d=l.d*(s.length+2)/n;SUB.push({s,a,b:a+d+(i==g.length-1?.2:0),c:l.k[0]});a+=d})}
window.dibuja=f=>{const t=f/FPS;ftime=t;const s=TL.S.find(s=>t<s.b-1e-6)||TL.S[TL.S.length-1],u=t-s.a;
 for(const a of AC)a.g.visible=false;bus.visible=vecinos.visible=false;cor.forEach(h=>h.visible=false);hojas.forEach(h=>h.visible=false);TR.forEach(p=>p.g.visible=true);
 const of=s.sitio=='oficina',otro=s.sitio=='propio';C.visible=!of&&!otro;O.visible=of;const ins=s.sitio=='habitacion';muro.visible=!ins;fuera.visible=!ins;bulto.visible=true;muro.castShadow=true;techo.castShadow=false;
 o.antes&&o.antes(s.n);PL[s.n](u,t,s.b-s.a);R.render(S,cam);x2.drawImage(R.domElement,0,0,W,H);
 xl.filter='blur(5px) brightness(.9) contrast(1.6)';xl.drawImage(cv,0,0,W/6,H/6);xl.filter='none';x2.globalCompositeOperation='screen';x2.globalAlpha=.11;x2.imageSmoothingQuality='high';x2.drawImage(lo,0,0,W,H);x2.globalAlpha=1;x2.globalCompositeOperation='source-over';
 const g=x2.createRadialGradient(W/2,H*.48,H*.32,W/2,H*.48,H*.66);g.addColorStop(0,'rgba(20,5,30,0)');g.addColorStop(1,'rgba(20,5,30,.42)');x2.fillStyle=g;x2.fillRect(0,0,W,H);
 o.encima&&o.encima(s.n,u,t,s);
 for(const c of SUB)if(t>=c.a&&t<c.b){const k=back((t-c.a)/.12);letra(c.s,s.suby||1395,86,color[c.c]||'#fff',.12,1,.86+.14*k);break}
 const ts=(o.sigue??TL.T-1.39);if(t>ts){const k=back((t-ts)/.25);x2.save();x2.translate(W/2,1560);x2.scale(k,k);x2.fillStyle='#e11446';x2.strokeStyle='#fff';x2.lineWidth=6;x2.beginPath();x2.roundRect(-400,-62,800,124,62);x2.fill();x2.stroke();x2.fillStyle='#fff';x2.font='900 54px M';x2.textAlign='center';x2.fillText('Síguenos para saber más',0,19);x2.restore()}
};
window.foto=(f,q=.93)=>{window.dibuja(f);return cv.toDataURL('image/jpeg',q)};window.TT=TL;
window.listo=1}

export {S,C,O,A,F,BX,MX,MY,MZ,ys,cam,sol,hemi,lamp,glow,LUZ,luz,cielo,camara,pon,abre,pers,plof,acostado,cora,voz,Ls,Ss,rnd,bus,persiana,hoj,muro,techo,bulto,manta,cartel,vecinos,fuera,luzWin,WINS,TR,COL,PEL,PI,puesto,placa,rh,rm,arbol,hoja,marco,mad,mad2,cor,hojas};
