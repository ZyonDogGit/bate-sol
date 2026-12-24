from playwright.sync_api import sync_playwright as S
import re,http.server,threading
FAKE=re.search(r'FAKE="""(.*?)"""',open('fluxo.py').read(),re.S).group(1)
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8133),H).serve_forever,daemon=True).start()
MI="window.google={maps:{Map:class{constructor(){}addListener(){}getZoom(){return 13}getBounds(){}},OverlayView:class{static preventMapHitsAndGesturesFrom(){}setMap(){}}}};setTimeout(ini)"
with S() as p:
 b=p.chromium.launch();U='http://127.0.0.1:8133/'
 def pag(k,js=FAKE,u='index.html'):
  g=b.new_context(viewport={'width':360,'height':640}).new_page();g.on('pageerror',lambda e:print('ERR',e));g.R=[]
  g.route('**/chave.js*',lambda r:r.fulfill(body="window.CHAVE_COMUM='%s'"%k,content_type='text/javascript'))
  g.route('**/maps.googleapis.com/**',lambda r:(g.R.append(r.request.url),r.fulfill(body=js,content_type='text/javascript')))
  g.goto(U+u);g.wait_for_timeout(500);return g
 g=pag('');print('sem chave: pede' if g.is_visible('#ky') and not g.R else 'sem chave: PROBLEMA')
 g=pag(' '+'C'*39+' ');print('comum: abre direto' if not g.locator('#ky').count() and 'key='+'C'*39 in g.R[0] else 'comum: PROBLEMA',g.inner_text('#sh')[:60].replace('\n',' '))
 g.evaluate('gm_authFailure()');print('limite: avisa sem pedir chave' if 'amanhã' in g.inner_text('#ms') and not g.locator('#ky').count() else 'limite: PROBLEMA')
 g=pag('C'*39,MI,'imoveis.html');print('imóveis: abre direto' if not g.is_visible('#k') and g.R else 'imóveis: PROBLEMA')
