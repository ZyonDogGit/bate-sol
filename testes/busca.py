from playwright.sync_api import sync_playwright as S
import re,http.server,threading
src=open('fluxo.py').read();FAKE=re.search(r'FAKE="""(.*?)"""',src,re.S).group(1)
LIB="""window.RUN={geo:1,aut:1};const CO=(n,r)=>[...(n?[{types:['street_number'],long_name:n,longText:n}]:[]),{types:['route'],long_name:r,longText:r}];
google.maps.Geocoder=class{async geocode(q){window.QG=q;if(!RUN.geo)throw 1;return{results:RUN.g||[]}}};
google.maps.importLibrary=async()=>({AutocompleteSuggestion:{fetchAutocompleteSuggestions:async q=>{window.QA=q;if(!RUN.aut)throw 1;return{suggestions:(RUN.a||[]).map(([t,n])=>({placePrediction:{text:{toString:()=>t},toPlace:()=>({fetchFields:async()=>({place:{location:{lat:-3.01,lng:-60},addressComponents:CO(n,'Rua Curió')}})})}}))}}},Place:{searchByText:async()=>({places:RUN.p||[]})}});
window.G9=n=>({types:['street_address'],formatted_address:'R. Curió'+(n?', '+n:'')+' - Nova Cidade, Manaus - AM, 69095-060',geometry:{location:{lat:-3.0,lng:-60}},address_components:CO(n,'Rua Curió')});"""
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8126),H).serve_forever,daemon=True).start()
with S() as p:
 b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=1.5);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.g*/**',lambda r:r.abort());g.route('**/predios.js',lambda r:r.fulfill(body='export const around=async()=>[]',content_type='text/javascript'));g.route('**/maps.googleapis.com/**',lambda r:r.fulfill(body=FAKE.replace('gmOk();',LIB+'gmOk();'),content_type='text/javascript'))
 g.add_init_script("localStorage.setItem('batesol-chave','%s')"%('A'*39));g.goto('http://127.0.0.1:8126/index.html');g.wait_for_timeout(500)
 Q='r. curió, 09, cidade nova 1, manaus, amazonas'
 def go(n,js,q=Q,click=True):
  g.evaluate("()=>{RUN={geo:1,aut:1};%s}"%js);g.fill('#q',q);g.press('#q','Enter');g.wait_for_timeout(250);print('##',n,'|',g.inner_text('#rl').replace('\n',' / '))
  if click:g.click('#rl button');g.wait_for_timeout(150);print('   ->',g.inner_text('#hi'),g.evaluate('M.z'))
 go('exato',"RUN.g=[G9('9')];RUN.a=[['Rua Curió, 9 - Cidade Nova, Manaus - AM','9']]",click=False);g.screenshot(path='q1.png');print(g.evaluate('[QG.address,QA.input,!!QG.bounds]'));g.click('#rl button');g.wait_for_timeout(150);print('   ->',g.inner_text('#hi'),g.evaluate('M.z'));g.screenshot(path='q2.png')
 go('só rua',"RUN.g=[G9('')]");g.screenshot(path='q3.png');go('outro número',"RUN.geo=0;RUN.a=[['Rua Curió, 57 - Cidade Nova, Manaus - AM','57']]");go('parecido',"RUN.g=[];RUN.p=[{displayName:'Variedades',formattedAddress:'R. Curió, 57',location:{lat:-3,lng:-60}}]")
 go('nada',"RUN.g=[]",click=False);go('fora do ar',"RUN.geo=0;RUN.aut=0;google.maps.importLibrary=async()=>{throw 1}",click=False)
 for q in('Rua X, 0123, Aracaju','69095-060','Av. 7 de setembro, nº 07'):g.fill('#q',q);g.press('#q','Enter');g.wait_for_timeout(100);print(q,'=>',g.evaluate('QG.address'))
