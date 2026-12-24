from playwright.sync_api import sync_playwright as S
import re,http.server,threading,math
FAKE=re.search(r'FAKE="""(.*?)"""',open('fluxo.py').read(),re.S).group(1)
MOCK="""const q=(id,x0,y0,x1,y1,f,h=0)=>({id,n:9,h,f,rings:[[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]]});export const around=async(la,lo)=>{if(self.FAIL)throw 1;const dx=(-37.0574-lo)*111320*Math.cos(la*Math.PI/180),dy=(la+10.9885)*111320;const L=[q('own',-10,-8,10,8,4),q('oeste',-50,-30,-30,30,self.FO??12),q('norte',-10,-40,10,-25,0),q('leste',25,-6,40,6,2)];for(const b of L)for(const r of b.rings)for(const p of r){p[0]+=dx;p[1]+=dy}return L}"""
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8127),H).serve_forever,daemon=True).start()
with S() as p:
 b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=1.5,timezone_id='America/Maceio',has_touch=True);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('CON',m.text) if m.type=='error' and 'ERR_FAILED' not in m.text else 0)
 g.route('**/fonts.g*/**',lambda r:r.abort());g.route('**/maps.googleapis.com/**',lambda r:r.fulfill(body=FAKE,content_type='text/javascript'));g.route('**/predios.js',lambda r:r.fulfill(body=MOCK,content_type='text/javascript'))
 g.add_init_script("localStorage.setItem('batesol-chave','%s')"%('A'*39));T=lambda s:g.inner_text(s).replace('\n',' | ')
 def ini(js='0'):
  g.goto('http://127.0.0.1:8127/index.html');g.evaluate(js);g.wait_for_timeout(300);g.evaluate("()=>M.l.click({latLng:{lat:()=>-10.9885,lng:()=>-37.0574-10/109279}})");g.evaluate("()=>M.setZoom(19)");g.evaluate("()=>M.l.click({latLng:{lat:()=>-10.9885,lng:()=>-37.0574-10/109279}})");g.click('#ok');g.wait_for_timeout(200);g.click('#b')
 def gira(a):
  d=g.locator('#tg').bounding_box();x,y,q=d['x']+d['width']/2,d['y']+d['height']/2,d['width']*.36;P=lambda a:(x+math.sin(math.radians(a))*q,y-math.cos(math.radians(a))*q);g.mouse.move(*P(180));g.mouse.down()
  for i in range(1,31):g.mouse.move(*P(180+(a-180)*i/30))
  g.mouse.up()

 cdp=c.new_cdp_session(g);Z=lambda k,p:cdp.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':p});cs=math.cos(math.radians(10.9885))
 K=2**20*256/(40075016.7*cs);CC=lambda:(lambda q:(round((q[1]+37.0574)*111320*cs,1),round((-10.9885-q[0])*111320,1)))(g.evaluate('()=>[M.c.lat,M.c.lng]'))
 def abre(x,y):
  J='()=>M.l.click({latLng:{lat:()=>%r,lng:()=>%r}})'%(-10.9885-y/111320,-37.0574+x/111320/cs);g.goto('http://127.0.0.1:8127/index.html');g.wait_for_timeout(300);g.evaluate(J);g.evaluate('()=>M.setZoom(19)');g.evaluate(J)
 abre(-10,0);print('tela1',T('#sh'));g.screenshot(path='y1.png');g.click('#ok');g.wait_for_timeout(200);print('tela2',T('#sh'),CC());g.screenshot(path='y2.png')
 g.evaluate('()=>M.l.click({latLng:{lat:()=>-10.9885,lng:()=>%r}})'%(-37.0574+3/111320/cs));print('toque na tela 2 (3,0):',CC())
 g.click('#b');g.wait_for_timeout(100);d=g.locator('#tg').bounding_box();X,Y=d['x']+d['width']/2,d['y']+d['height']/2
 g.touchscreen.tap(X-13*K,Y);g.wait_for_timeout(80);print('toque na seta (-10,0):',CC());A=lambda:g.evaluate("document.getElementById('ar').getAttribute('transform')");print('ângulo após toque',A())
 q=d['width']*.36;Z('touchStart',[{'x':X,'y':Y+q}]);[Z('touchMove',[{'x':X-math.sin(math.radians(i*9))*q,'y':Y+math.cos(math.radians(i*9))*q}]) for i in range(1,11)];Z('touchEnd',[]);g.wait_for_timeout(60);print('girou com o dedo',A(),'ponto parado',CC());g.screenshot(path='y3.png')
 g.click('#a');g.wait_for_timeout(100);print('REF ponto na parede',T('#an'))


 def mostra(m,f):g.evaluate(f"()=>{{const h=document.getElementById('hr');h.value={m};h.oninput()}}");g.wait_for_timeout(80);print(m,T('#hv'),T('#nw'),'| aviso:',T('#av') if g.is_visible('#av') else '-');g.screenshot(path=f)
 print(T('#top'));mostra(760,'z1.png');g.click('#sv');g.wait_for_timeout(120);print('toque na linha:',T('#hv'),T('#av'));g.screenshot(path='z2.png');mostra(960,'z3.png')
 g.evaluate("()=>{const h=document.getElementById('hr');h.value=780}");g.click('#pl');seq=[]
 for _ in range(60):g.wait_for_timeout(60);seq.append(T('#hv'))
 print('animação',[(x,seq.count(x)) for x in dict.fromkeys(seq) if seq.count(x)>4])
 g.click('[data-d="3"]');g.wait_for_timeout(80);print('inverno',T('#top'))
 g.set_viewport_size({'width':360,'height':640})
 abre(10,0);g.click('#ok');g.wait_for_timeout(200);g.click('#b');[g.click('.sp button:nth-of-type(1)') for _ in range(2)];gira(90);g.click('#a');g.wait_for_timeout(100);print('leste',T('#top'));
 if g.is_visible('#sv'):g.click('#sv');g.wait_for_timeout(80);print(T('#av') if g.is_visible('#av') else '-')
 g.screenshot(path='z4.png');print('largura',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
