from playwright.sync_api import sync_playwright as S
import http.server,threading,sys
FAKE="""window.google={maps:{importLibrary:async()=>({Place:{searchByText:async q=>{window.Q=q;if(q.textQuery=='erro')throw 1;return{places:q.textQuery=='nada'?[]:[{displayName:'Rua <b>X',formattedAddress:'Aracaju',location:{lat:-10.9,lng:-37.05}}]}}}}),Map:class{constructor(el,o){this.o=o;this.c=o.center;this.z=o.zoom;this.l={};window.M=this;el.style.background='repeating-linear-gradient(35deg,#4a4f45 0 22px,#6b6a5c 22px 44px)'}addListener(n,f){this.l[n]=f}setOptions(o){Object.assign(this.o,o)}panTo(c){this.c={lat:c.lat(),lng:c.lng()}}getCenter(){return{lat:()=>this.c.lat,lng:()=>this.c.lng}}setCenter(c){this.c=c}setZoom(z){this.z=z}getZoom(){return this.z}}}};gmOk();"""
TAP="()=>M.l.click({latLng:{lat:()=>-10.9885,lng:()=>-37.0574}})"
EM="()=>{clearInterval(window.I);window.H=227;I=setInterval(()=>dispatchEvent(new DeviceOrientationEvent('deviceorientationabsolute',{alpha:(720-H)%360,beta:3,gamma:1,absolute:true})),16)}"
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8125),H).serve_forever,daemon=True).start()
import math
def drag(g):
 # gira de 205 até 90 seguindo um arco com toque real
 d=g.locator('#tg').bounding_box();x,y,q=d['x']+d['width']/2,d['y']+d['height']/2,d['width']*.36;s=g.context.new_cdp_session(g)
 A=lambda:round(float(g.evaluate("document.getElementById('ar').getAttribute('transform').match(/[\\d.]+/)[0]")))
 P=lambda a:[{'x':x+math.sin(math.radians(a))*q,'y':y-math.cos(math.radians(a))*q}]
 T=lambda k,p:s.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':p})
 a0=A();T('touchStart',P(300));T('touchEnd',[]);g.wait_for_timeout(60);print('toque simples:',a0,'->',A())
 T('touchStart',P(a0));z=[]
 for a in range(a0,89,-5):T('touchMove',P(a));g.wait_for_timeout(20);z.append(A())
 T('touchMove',P(90));g.wait_for_timeout(40);T('touchEnd',[]);print('arraste:',z[::4],A())
 T('touchStart',P(10))
 for a in range(10,-31,-4):T('touchMove',P(a));g.wait_for_timeout(10)
 for a in range(-30,11,4):T('touchMove',P(a));g.wait_for_timeout(10)
 T('touchMove',P(10));g.wait_for_timeout(40);T('touchEnd',[]);print('longe da seta, ida e volta:',A())
with S() as p:
 b=p.chromium.launch()
 def new(geo,w=390,h=760,key=True):
  c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,has_touch=True,timezone_id='America/Maceio',geolocation=geo,permissions=['geolocation'] if geo else []);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.g*/**',lambda r:r.abort());g.route('**/predios.js',lambda r:r.fulfill(body='export const around=async()=>[]',content_type='text/javascript'));g.route('**/maps.googleapis.com/**',lambda r:r.fulfill(body=FAKE,content_type='text/javascript'))
  if key:g.add_init_script("localStorage.setItem('batesol-chave','%s')"%('A'*39))
  g.goto('http://127.0.0.1:8125/index.html');g.wait_for_timeout(500);return g
 GEO={'latitude':-10.98866,'longitude':-37.05728,'accuracy':20};t=lambda g,s:g.inner_text(s).replace('\n',' | ')
 g=new(None,key=False);print('sem chave:',t(g,'#ms'));g.fill('#ky','A'*39);g.click('text=Abrir');g.wait_for_timeout(400);print('sem gps:',t(g,'#sh'),g.evaluate('M.z'));g.evaluate(TAP);print(t(g,'#sh'),g.evaluate('M.z'))
 for w,h in((390,760),(360,600)):
  g=new(GEO,w,h);print(w,'T1',t(g,'#sh'),g.evaluate('M.z'),'anúncio',g.is_visible('#ad'));g.screenshot(path=f's0_{w}.png')
  g.fill('#q','rua x');g.press('#q','Enter');g.wait_for_timeout(200);print('busca',t(g,'#rl'));g.click('#rl button');print(t(g,'#sh'),g.evaluate('M.c'));g.fill('#q','erro');g.press('#q','Enter');g.wait_for_timeout(100);print(t(g,'#rl'))
  g.evaluate(TAP);print(t(g,'#sh'));g.screenshot(path=f's1_{w}.png');g.evaluate('M.l.dragstart()');print('arrastou:',t(g,'#sh'));g.evaluate(TAP);g.click('#ok');print('T2',t(g,'#top'),t(g,'#sh'));g.screenshot(path=f's2_{w}.png')
  g.click('#a');g.screenshot(path=f's3_{w}.png');g.evaluate(EM);g.click('#a');g.wait_for_timeout(2500);g.screenshot(path=f's4_{w}.png');g.wait_for_timeout(3500);print('T3',t(g,'#top'),t(g,'#sh'));g.screenshot(path=f's5_{w}.png')
  g.click('#a');g.wait_for_timeout(2600);print('T4',t(g,'#top'),t(g,'#sh'),'anúncio',g.is_visible('#ad'));g.click('#pl');g.evaluate("()=>{const h=document.getElementById('hr');h.value=930;h.oninput()}");g.screenshot(path=f's6_{w}.png')
  for i in range(1,5):g.click(f'[data-d="{i}"]');print('  ',t(g,'#top'))
  g.go_back();g.wait_for_timeout(200);print('voltar:',t(g,'#top'));drag(g);g.click('#a');print('leste:',t(g,'#top'));g.click('#ot');print('outro:',t(g,'#sh'));print('largura',g.evaluate('document.documentElement.scrollWidth'),g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.scrollWidth>b.clientWidth+1).length"))
 g.evaluate('clearInterval(I)');g.evaluate(TAP);g.click('#ok');g.click('#a');g.click('#a');g.wait_for_timeout(6600);print('falha:',t(g,'#ms'));g.click('#a');print(t(g,'#top'))
