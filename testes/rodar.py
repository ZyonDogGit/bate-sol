"""Roda os testes em uma pasta temporária: python3 testes/rodar.py [nome]
Precisa de: pip install playwright && playwright install chromium
O mapa do Google e os dados de prédios são simulados, então não gasta a chave."""
import glob,os,shutil,subprocess,sys,tempfile
raiz=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# trechos que precisam aparecer na saída de cada teste (datas fixas; "Hoje" muda todo dia)
ESPERA={'fluxo':['T4'],'busca':['exato'],'janela':['tela2','REF ponto na parede Pega sol da tarde','sem dados:'],
'resumo':['Sem sol direto de março a setembro','em parte do ano'],'sombra':['No inverno, das 11:43 às 13:22','O vizinho começa a fazer sombra'],
'vizinho':['antes: Há um vizinho que pode','abriu sozinho: 1 andar, Pronto','abriu e voltou: Conta a sombra','ficou salvo: Conta a sombra','atrás da janela: Conta a sombra','fila de trás: Conta a sombra','andar alto: Há um vizinho que pode','dois na frente: Há vizinhos','primeiro: Próximo vizinho','segundo: Pronto','passou por todos: Conta a sombra','dedo ao lado do ?: Conta a sombra dos vizinhos, novos 0','toque sem querer: novos 0','prédio que falta: 2 andares, novos 1'],
'ponto':['toque: (0.0, 0.0)','arrastou: (4.0, -3.0)','continua marcado: True','confirmou: (4.0, -3.0)','confirmou no meio do movimento: (0.0, 0.0)','sem ponto: False','tocou de novo: (-6.0, 2.0)'],
'andar':['No cadastro, este prédio vai até','largura 0'],
'chave':['sem chave: pede','comum: abre direto','limite: avisa sem pedir chave','imóveis: abre direto'],
'imoveis':['10 para alugar e 10 à venda aqui']}
falhou=0;pasta=tempfile.mkdtemp(prefix='batesol-')
for f in ['index.html','imoveis.html','predios.js']+glob.glob('testes/*.py',root_dir=raiz):shutil.copy(os.path.join(raiz,f),pasta)
open(os.path.join(pasta,'chave.js'),'w').write("window.CHAVE_COMUM='';")  # nunca usa a chave de verdade
for nome in sys.argv[1:] or ESPERA:
 r=subprocess.run([sys.executable,nome+'.py'],cwd=pasta,capture_output=True,text=True,timeout=240);s=r.stdout
 e=[x for x in ESPERA[nome] if x not in s]+[l for l in s.splitlines() if l.startswith('ERR')]+(r.stderr.splitlines()[-1:] if r.returncode else [])
 print(('FALHOU ' if e else 'ok     ')+nome,*e,sep='\n   ' if e else '');falhou|=bool(e)
print('Telas e imagens em',pasta);sys.exit(falhou)
