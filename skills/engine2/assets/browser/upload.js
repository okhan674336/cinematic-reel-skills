/* Put a large video into a website's upload box through the browser tool, which accepts only about 3.8 MB per call.
   1. scripts/social.sh cuts the video into part_00.bin, part_01.bin, ... and prints its size and SHA-256.
   2. Run this whole file in the page. It adds a small box named "KL receiver" (bottom left) and catches the site's own hidden box.
   3. With file_upload, give each part to "KL receiver", one call each. KL.have() lists what has arrived.
   4. Click the site's own "add video" button. The file window is held back, and KL.boxes() shows the box it wanted.
   5. await KL.join('upload.mp4', SHA256)      -> must answer ok:true
   6. KL.give(KL.boxes().length-1)              -> the site receives the finished file
   7. KL.stop() when done, so normal file windows work again. */
(()=>{if(window.KL)return'already here';
 const parts={},seen=[],click=HTMLInputElement.prototype.click;let file=null;
 const box=document.createElement('input');box.type='file';box.multiple=true;box.setAttribute('aria-label','KL receiver');
 box.style.cssText='position:fixed;left:8px;bottom:8px;z-index:2147483647;width:240px;height:34px;opacity:1;background:#fff';
 box.addEventListener('change',()=>{for(const f of box.files)parts[f.name]=f});
 document.body.appendChild(box);
 HTMLInputElement.prototype.click=function(){if(this.type==='file'&&this!==box){if(!seen.includes(this))seen.push(this);return}return click.call(this)};
 const all=()=>{for(const i of document.querySelectorAll('input[type=file]'))if(i!==box&&!seen.includes(i))seen.push(i);return seen};
 window.KL={
  have:()=>Object.keys(parts).sort().map(k=>k+' '+parts[k].size),
  boxes:()=>all().map((i,n)=>n+' accept='+(i.accept||'any')+' onpage='+i.isConnected),
  join:async(name,sha,type='video/mp4')=>{const b=new Blob(Object.keys(parts).sort().map(k=>parts[k]),{type}),
   h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',await b.arrayBuffer()))].map(x=>x.toString(16).padStart(2,'0')).join('');
   const ok=h===sha;file=ok?new File([b],name,{type}):null;return{ok,bytes:b.size,sha:h}},
  give:n=>{if(!file)return'join first: the checksum has not matched';const i=all()[n];if(!i)return'no such box';const d=new DataTransfer();d.items.add(file);i.files=d.files;
   i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}));return'given '+file.name+' '+file.size},
  clear:()=>{for(const k in parts)delete parts[k];file=null},
  stop:()=>{HTMLInputElement.prototype.click=click;box.remove();delete window.KL}};
 return'ready'})();
