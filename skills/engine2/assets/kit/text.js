/* ---------- captions, labels, brand: shared by every reel ----------
   Fixed places, so nothing collides:
     y 240-280    YOUR BRAND on the left, the honest note (S.simp) on the right
     y 290-490    captions
     y 500-1330   the machine, with labels at its sides
     y 1330-1520  big number, tag or bars (S.big)
   Below 1540 the apps draw their own text. The project's overlay.js supplies icon(x,t) and, if it wants, NOTE(). */
const OC=document.createElement('canvas');OC.width=1080;OC.height=1920;const X=OC.getContext('2d'),YL='#FFD714';
await Promise.all([document.fonts.load('700 64px Poppins'),document.fonts.load('500 40px Poppins')]);
/* every drawn word is noted with its box, which is what textcheck.py reads */
let TX=[],TAG='';
{const draw=X.fillText.bind(X);X.fillText=(s,x,y,...r)=>{draw(s,x,y,...r);s=String(s);if(!TAG||!s.trim())return;const m=X.measureText(s),q=X.getTransform(),xs=[],ys=[];
 for(const u of[x-m.actualBoundingBoxLeft,x+m.actualBoundingBoxRight])for(const v of[y-m.actualBoundingBoxAscent,y+m.actualBoundingBoxDescent]){xs.push(q.a*u+q.c*v+q.e);ys.push(q.b*u+q.d*v+q.f)}
 TX.push({k:TAG,s,a:X.globalAlpha,b:[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)].map(Math.round)})}}
const scr=p=>{pv.set(p[0],p[1]+EY,p[2]).project(cam);return[(pv.x*.5+.5)*1080,(.5-pv.y*.5)*1920]};
function label(l,t){const a=clamp(l.a,0,1);if(a<=0)return;const[x,y]=scr(l.p),X1=l.x,Y1=l.y,g=ez(Math.min(1,a*1.6)),c=l.c||'#fff';X.save();X.globalAlpha=Math.min(1,a*3);X.strokeStyle=c;X.fillStyle=c;X.lineWidth=4;X.shadowColor='rgba(0,0,0,.8)';X.shadowBlur=10;X.beginPath();X.arc(x,y,9,0,7);X.fill();X.beginPath();X.moveTo(x,y);X.lineTo(mix(x,X1,g),mix(y,Y1,g));X.stroke();const b=ez((a-.35)/.5);if(b>0){X.globalAlpha=b;const lt=l.al==='l';X.textAlign=lt?'left':'right';X.font='700 46px Poppins';const w=Math.max(X.measureText(l.t).width,l.s?(X.font='500 36px Poppins',X.measureText(l.s).width):0);X.shadowBlur=0;X.fillStyle='rgba(6,10,14,.62)';const px=lt?X1:X1-w-36,ph=l.s?118:74;X.beginPath();X.roundRect(px,Y1-ph/2,w+36,ph,12);X.fill();X.fillStyle=c;X.fillRect(lt?px:px+w+36-6,Y1-ph/2,6,ph);X.fillStyle='#fff';X.font='700 46px Poppins';const tx=lt?px+20:px+w+16;X.fillText(l.t,tx,Y1+(l.s?-4:16));if(l.s){X.font='500 36px Poppins';X.fillStyle=c;X.fillText(l.s,tx,Y1+40)}}X.restore()}
/* one short phrase at a time, each word on its own onset; a phrase a little too wide shrinks to stay on one line */
function captions(t){const c=TL.caps.find(c=>t>=c.t0-.02&&t<c.t1);if(!c)return;const lines=[[]];let w=0,sc=1;const F=q=>`700 ${(q.h?84:66)*sc}px Poppins`,f=q=>{X.font=F(q);return X.measureText(q.w).width};
 {const all=c.w.reduce((a,q)=>a+f(q)+20,-20);if(all>900&&all<1240)sc=900/all}
 for(const q of c.w){const k=f(q);if(w+k>910&&lines[lines.length-1].length){lines.push([]);w=0}lines[lines.length-1].push([q,k]);w+=k+20}
 lines.forEach((ln,i)=>{const tw=ln.reduce((a,b)=>a+b[1]+20,-20);let x=540-tw/2;const y=(lines.length>1?364:384)+i*92;for(const[q,k]of ln){const a=eo((t-q.t)/.17);if(a>0){X.save();X.globalAlpha=a;X.font=F(q);X.textAlign='left';X.shadowColor='rgba(0,0,0,.9)';X.shadowBlur=16;X.shadowOffsetY=4;X.fillStyle=q.y?YL:'#fff';X.fillText(q.w,x,y+14*(1-a));X.restore()}x+=k+20}})}
function brand(){X.save();X.shadowColor='rgba(0,0,0,.8)';X.shadowBlur=10;X.fillStyle='#fff';X.globalAlpha=.7;X.font='700 34px Poppins';X.textAlign='left';TAG='brand';X.fillText('YOUR BRAND',64,268);
 const n=typeof NOTE==='function'?NOTE():S.simp;if(n){TAG='note';X.globalAlpha=.92;X.font='500 34px Poppins';X.textAlign='right';X.fillText(n,1016,268)}X.restore()}
function overlay(t){TX=[];TAG='';X.clearRect(0,0,1080,1920);X.drawImage($('c'),0,0,1080,1920);let g=X.createLinearGradient(0,190,0,600);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.4,'rgba(0,0,0,.27)');g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,190,1080,410);
 S.lab.forEach((l,i)=>{TAG='label '+(i+1);label(l,t)});TAG='big';if(S.big)S.big(t);TAG='caption';captions(t);brand();TAG='';
 const pr=t/DUR;X.fillStyle='rgba(255,255,255,.22)';X.fillRect(0,1911,1080,6);X.fillStyle=YL;X.fillRect(0,1911,1080*pr,6);icon(clamp(1080*pr,16,1064),t)}
