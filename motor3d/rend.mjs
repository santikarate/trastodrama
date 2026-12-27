// node rend.mjs CARPETA fotos t1 t2...  |  node rend.mjs CARPETA video f0 f1 salida.mp4
import {chromium} from 'playwright-core';import fs from 'fs';import http from 'http';import {spawn} from 'child_process';import path from 'path';
const [,,tmp,modo,...a]=process.argv,base=path.dirname(new URL(import.meta.url).pathname);
const A={'/b.js':tmp+'/b.js','/M.ttf':base+'/../motor/fuentes/Montserrat.ttf'};
const html=`<!doctype html><meta charset=utf-8><body style="margin:0"><script>const ff=new FontFace('M','url(M.ttf)',{weight:'100 900'});ff.load().then(x=>{document.fonts.add(x);const s=document.createElement('script');s.src='b.js';document.body.append(s)});</script>`;
const srv=http.createServer((q,r)=>{const u=q.url.split('?')[0];A[u]?r.end(fs.readFileSync(A[u])):u=='/'?(r.setHeader('content-type','text/html'),r.end(html)):(r.statusCode=404,r.end())}).listen(0,'127.0.0.1');
const busca=()=>{for(const d of[process.env.PLAYWRIGHT_BROWSERS_PATH,'/opt/pw-browsers',process.env.HOME+'/.cache/ms-playwright'])if(d&&fs.existsSync(d))for(const x of fs.readdirSync(d).filter(x=>/^chromium-/.test(x)).sort().reverse())for(const s of['chrome-linux64','chrome-linux']){const f=`${d}/${x}/${s}/chrome`;if(fs.existsSync(f))return f}for(const f of['/usr/bin/google-chrome','/usr/bin/chromium'])if(fs.existsSync(f))return f;throw Error('No hay Chromium: npx playwright-core install --with-deps chromium')};
const b=await chromium.launch({executablePath:busca(),args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});let mal=0;
const p=await b.newPage();p.on('pageerror',e=>{mal=1;console.error('ERROR',e.message,e.stack?.slice(0,500))});
await p.goto(`http://127.0.0.1:${srv.address().port}/?rs=${modo=='fotos'?.4:1}`);await p.waitForFunction('window.listo',null,{timeout:90000}).catch(()=>{console.error('ERROR: la escena no arranca');process.exit(1)});
const jpg=async(f,q)=>Buffer.from((await p.evaluate(([f,q])=>window.foto(f,q),[f,q])).split(',')[1],'base64');
if(modo=='fotos'){let i=0;for(const t of a)fs.writeFileSync(`${tmp}/f_${String(i++).padStart(3,'0')}.jpg`,await jpg(Math.round(+t*30),.85))}
else{const[f0,f1,o]=[+a[0],+a[1],a[2]];const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],{stdio:['pipe','inherit','inherit']});
 for(let f=f0;f<f1;f++){const d=await jpg(f,.95);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',c=>{mal||=c;r()}))}
await b.close();srv.close();process.exit(mal?1:0);
