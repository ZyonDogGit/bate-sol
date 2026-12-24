# Bate Sol

App web (celular) que diz se uma janela pega sol de manhã ou à tarde, contando a sombra dos prédios vizinhos. Deve funcionar no Brasil todo. No ar: https://zyondoggit.github.io/bate-sol/ (GitHub Pages, branch `main`: todo push publica em cerca de 1 minuto).

Fale em português simples e direto, com link para testar no celular (`?v=N` evita a versão antiga em cache).

## Arquivos
- `index.html`: o app inteiro, sem framework e sem etapa de build.
- `imoveis.html`: exemplo de mapa com imóveis à venda e para alugar em Aracaju. Anúncios inventados, só o bairro e o ponto na rua são reais.
- `fonte/predios.js` gera `predios.js` (`npm install && npm run predios`). Lê os prédios do Overture Maps. O endereço tem uma data de versão, que precisa ser trocada quando sair do ar.
- `testes/`: `npm run teste`. Mapa e prédios simulados.
- `PENDENCIAS.md`: ideias guardadas.

## Telas (`go(n)`)
1. Achar o imóvel no mapa e tocar na parede da janela. O pino fica no meio da tela; arrastar o mapa acerta a posição
2. Medir com o celular (bússola) ou marcar no mapa
3. Conferir a seta e escolher o andar. Arrastar gira; toque curto muda o ponto
4. Resultado: resposta escrita, animação e estações. Única tela com anúncio
5. Corrigir os vizinhos (andares ou prédio que falta)
6. Resumo do ano

## Como a conta funciona
- Sol: fórmula da NOAA. Bússola: corrige a declinação magnética pela grade `G` (WMM-2025).
- Coordenadas em metros a partir da janela: x para leste, y para o sul.
- `shade()` acha o prédio da janela (o que está atrás dela), encosta o ponto na parede se estiver a até 6 m e monta o horizonte `hz`. `dia()` soma o sol do dia; `linha()` classifica cada minuto (0 sem sol, 1 sol, 2 vizinho).
- 1 andar = 3 m. No cadastro o térreo conta como andar; na tela da seta, não. O app avisa ao passar do último andar conhecido. Vizinho sem altura conta 1 andar. O app só avisa dos que importam (`doubts()`): os que fazem sombra ou podem fazer, por serem o primeiro prédio na direção do sol. "Conferir" abre direto o mais próximo e passa por todos. Abrir um vizinho e voltar aceita o número da tela. Prédio acrescentado começa em 0; se ficar em 0, é apagado.

## Regras
- `chave.js` guarda a chave comum do Google Maps e é público. Só pode ter chave restrita ao site `https://zyondoggit.github.io`, às 3 APIs usadas (Maps JavaScript, Geocoding, Places New) e com limite diário. Quem cola a chave é o dono. Vazio, o app pede a chave de cada aparelho (`localStorage`, `batesol-chave`).
- Não traçar contornos de prédios sobre a foto do Google, nem com IA: os termos proíbem (3.2.3 c).
- Contorno do Google (SearchDestinations) já foi testado e descartado pelo dono: erra muito.
- GlobalBuildingAtlas não serve: licença sem uso comercial.
- Manter o crédito "© OpenStreetMap e Overture Maps" (ODbL).
- Vizinhos: automático primeiro, correção manual só quando o app errar.

## Ainda não conferido
- Horários comparados com o sol de verdade (em andamento no Mar Grande, 24/12/2026: às 9h20 o sol batia como previsto, mas a aba do telhado ao lado tapava metade da janela, e o app não conta isso).
- Uso em iPhone.
- Marquise, telhado e varanda ficam de fora por decisão do dono: o app dá uma noção geral. Os horários seguem exatos na tela até haver testes suficientes.
