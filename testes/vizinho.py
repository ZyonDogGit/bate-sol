# aviso de vizinho sem altura: só para quem faz ou pode fazer sombra na janela
from playwright.sync_api import sync_playwright as S
import re,http.server,threading,math
FAKE=re.search(r'FAKE="""(.*?)"""',open('fluxo.py').read(),re.S).group(1)
# janela em (0,0), virada para o leste; prédio próprio a oeste do ponto. L = [id,x0,y0,x1,y1,andares]
MOCK="""export const around=async(la,lo)=>[['own',-20,-8,0,8,4],...self.L].map(([id,a,b,c,d,f])=>({id,n:9,h:0,f,rings:[[[a,b],[c,b],[c,d],[a,d]]]}))"""
FRENTE="['frente',15,-15,25,15,0]";ATRAS="['atras',-45,-15,-30,15,0]";FILA2="['fila2',30,-15,40,15,0]"
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8134),H).serve_forever,daemon=True).start()
with S() as p:
 b=p.chromium.launch()
 def abre(L,sobe=0,g=None):
  if not g:
   g=b.new_context(viewport={'width':390,'height':760},device_scale_factor=1.5,timezone_id='America/Maceio',has_touch=True).new_page();g.on('pageerror',lambda e:print('ERR',e))
   g.route('**/fonts.g*/**',lambda r:r.abort());g.route('**/maps.googleapis.com/**',lambda r:r.fulfill(body=FAKE,content_type='text/javascript'));g.route('**/predios.js',lambda r:r.fulfill(body=MOCK,content_type='text/javascript'))
   g.add_init_script("localStorage.setItem('batesol-chave','%s')"%('A'*39))
  g.goto('http://127.0.0.1:8134/index.html');g.evaluate('self.L=[%s]'%L);g.wait_for_timeout(300)
  J="()=>M.l.click({latLng:{lat:()=>-10.9885,lng:()=>-37.0574}})";g.evaluate(J);g.evaluate('()=>M.setZoom(19)');g.evaluate(J);g.click('#ok');g.wait_for_timeout(200);g.click('#b')
  d=g.locator('#tg').bounding_box();x,y,q=d['x']+d['width']/2,d['y']+d['height']/2,d['width']*.36;g.mouse.move(x,y+q);g.mouse.down()
  for i in range(1,31):a=math.radians(180-3*i);g.mouse.move(x+math.sin(a)*q,y-math.cos(a)*q)
  g.mouse.up()
  while g.inner_text('.sp span')!='Térreo':g.locator('.sp button').nth(0).click()
  for _ in range(sobe):g.locator('.sp button').nth(1).click()
  g.click('#a');g.wait_for_timeout(100);return g
 def toca(g,x,y):
  d=g.locator('#ov').bounding_box();u=2**19*256/(40075016.7*math.cos(math.radians(10.9885)));g.touchscreen.tap(d['x']+d['width']/2+x*u,d['y']+d['height']/2+y*u);g.wait_for_timeout(80)
 N=lambda g:g.inner_text('#nt');Q=lambda g:g.evaluate("[...document.querySelectorAll('#ov text')].filter(t=>t.textContent=='?').length")
 g=abre(FRENTE+','+ATRAS+','+FILA2);print('antes:',N(g));g.screenshot(path='n1.png')
 g.click('#cz');g.wait_for_timeout(80);print('abriu sozinho:',g.inner_text('.sp span'),'andar,',g.inner_text('#a'));g.screenshot(path='n2.png');g.click('#bk');g.wait_for_timeout(100);print('abriu e voltou:',N(g));g.screenshot(path='n4.png')
 print('ficou salvo:',N(abre(FRENTE,0,g)))
 print('atrás da janela:',N(abre(ATRAS)))
 print('fila de trás:',N(abre(FRENTE.replace(',0]',',1]')+','+FILA2)))
 print('andar alto:',N(abre(FRENTE,3)))
 g=abre("['a',15,-15,25,-1,0],['b',15,1,25,15,0]");print('dois na frente:',N(g));g.click('#cz');g.wait_for_timeout(60);print('primeiro:',g.inner_text('#a'));g.screenshot(path='n3.png');g.click('#a');g.wait_for_timeout(60);print('segundo:',g.inner_text('#a'));g.click('#a');g.wait_for_timeout(100);print('passou por todos:',N(g))
 M="Object.keys(JSON.parse(localStorage.getItem('batesol-andares')||'{}')).filter(k=>k.startsWith('m:')).length"
 # dois pequenos: abre um sozinho; o dedo cai 2 m ao lado do outro
 g=abre("['p1',15,-9,20,-4,0],['p2',18,6,23,11,0],['casa',18,11.5,30,20,0]");g.click('#cz');toca(g,20.5,13);g.click('#bk');g.wait_for_timeout(100);print('dedo ao lado do ?:',N(g).split('.')[0]+', novos',g.evaluate(M))
 g=abre(ATRAS);g.click('#cz');toca(g,20,30);g.click('#bk');g.wait_for_timeout(100);print('toque sem querer: novos',g.evaluate(M))
 g.click('#cz');toca(g,20,30);[g.locator('.sp button').nth(1).click() for _ in range(2)];print('prédio que falta:',g.inner_text('.sp span'),end=' andares, ');g.click('#a');g.wait_for_timeout(100);print('novos',g.evaluate(M))
