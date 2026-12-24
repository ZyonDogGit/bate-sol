from playwright.sync_api import sync_playwright as S
import http.server,threading,functools
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8131),functools.partial(H,directory='.')).serve_forever,daemon=True).start()
G="""(()=>{const OV=[];const w=(p,z)=>{const s=256*2**z,y=Math.sin(p.lat*Math.PI/180);return{x:(p.lng/360+.5)*s,y:(.5-Math.log((1+y)/(1-y))/(4*Math.PI))*s}};
class Map{constructor(e,o){this.e=e;this.c=o.center;this.z=o.zoom;this.l={};this.d=document.createElement('div');this.d.style.cssText='position:absolute;inset:0;overflow:hidden';e.append(this.d);window.M=this;setTimeout(()=>this.r())}
px(p){const a=w(p,this.z),b=w(this.c,this.z);return{x:a.x-b.x+innerWidth/2,y:a.y-b.y+innerHeight/2}}r(){OV.forEach(o=>o.draw());(this.l.idle||[]).forEach(f=>f())}getZoom(){return this.z}setZoom(z){this.z=z;(this.l.zoom_changed||[]).forEach(f=>f());this.r()}setCenter(c){this.c=c;this.r()}panTo(c){this.setCenter(c)}panBy(){}addListener(n,f){(this.l[n]??=[]).push(f)}getBounds(){return{contains:p=>{const q=this.px(p);return q.x>0&&q.y>0&&q.x<innerWidth&&q.y<innerHeight}}}}
class OverlayView{static preventMapHitsAndGesturesFrom(){}setMap(m){this.m=m;OV.push(this);this.onAdd()}getPanes(){return{floatPane:this.m.d}}getProjection(){return{fromLatLngToDivPixel:p=>this.m.px(p)}}}
window.google={maps:{Map,OverlayView}};ini()})()"""
with S() as p:
 b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':780},has_touch=True);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));T=lambda s:g.inner_text(s).replace('\n',' | ')
 g.route('**/maps.googleapis.com/**',lambda r:r.fulfill(body=G,content_type='text/javascript'))
 U='http://127.0.0.1:8131/imoveis.html';g.goto(U);print('chave?',g.is_visible('#k'));g.evaluate("localStorage.setItem('batesol-chave','x')");g.goto(U);g.wait_for_timeout(200);print(T('#n'));g.screenshot(path='i1.png')
 g.click('[data-f=a]');print(T('#n'));g.click('[data-f=v]');print(T('#n'));g.click('[data-f=""]')
 g.evaluate('M.c={lat:-10.930,lng:-37.056};M.setZoom(14)');print(T('#n'));g.screenshot(path='i2.png');g.evaluate('M.setZoom(15)');g.screenshot(path='i3.png')
 g.locator('.p.v:visible').nth(2).evaluate('e=>e.click()');g.wait_for_timeout(50);print(T('#c'));g.screenshot(path='i4.png');g.click('[data-f=a]');print('fechou',not g.is_visible('#c'),T('#n'));print('largura',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
