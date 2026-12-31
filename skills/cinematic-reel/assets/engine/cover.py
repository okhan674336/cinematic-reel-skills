import base64,json
from still import *
TL=json.load(open('timeline.json'))
with sync_playwright() as p:
    b,pg=open_page(p,1080); c=b.new_page(); c.goto('http://localhost:8123/comp.html'); c.wait_for_function('window.ready===1')
    pg.evaluate('c=>setCues(c)',TL['local']); m=pg.evaluate("drawState(`{pos:[0,40,60],look:[0,40.5,0],fov:62,near:59.25,shaft:.5,low:[.7,.7,.4,.4,.7,.7,.4,.4],amb:.5,p1:{p:[0,41,-7],i:760,c:0xffb070},p2:{p:[0,12,-4],i:800,c:0x6f9cff},exp:1.1,fog:.002,dust:.2,mark:{a:[-18.3,35.0,0],b:[18.3,35.0,0]}}`)"); c.evaluate('u=>load(u)',pg.evaluate('grab(.95)')); c.evaluate("m=>{window.mk=m}",m); c.evaluate("window.clean=1;TL.frames=1e9;frame(0,{})")
    c.evaluate("""()=>{const g=x.createLinearGradient(0,0,0,760);g.addColorStop(0,'rgba(6,16,32,.42)');g.addColorStop(.5,'rgba(6,16,32,.30)');g.addColorStop(1,'rgba(6,16,32,0)');x.fillStyle=g;x.fillRect(0,0,1080,760);const fit=(s,y,col,w)=>{let z=200;x.font=z+'px P';z=z*w/x.measureText(s).width;txt(s,540,y,z,col,'center',.13)};fit('YAHAN BOLO,',190,'#fff',800);fit('38m DOOR SUNO?',372,Y,980);const A=pt(window.mk.a),B1=pt(window.mk.b),y=A[1]-4;ln([A[0]+44,y],[B1[0]-44,y],Y,9);dot(A,'',Y,1.35);dot(B1,'',Y,1.35);txt('KAISE?',540,y-150,170,'#fff','center',.13)}""")
    open('cover.jpg','wb').write(base64.b64decode(c.evaluate('c.toDataURL("image/jpeg",.94)').split(',')[1])); b.close()
