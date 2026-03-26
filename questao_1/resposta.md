# Resposta

Assumindo que o API é público, apenas seria necessário fazer uma requisição direta ao API que trás os dados que populam a tabela.
Como não seria possível usar uma função que faria o site esperar 2 segundos para carregar com a biblioteca "request", o mais apropriado seria ir pegar os dados diretamente da API.
Numa investigação do problema, eu utilizaria o DevTools do navegador (F12), e buscaria na aba NetWork, e filtraria por Fetch/XHR e encontraria qual requisição está trazendo os dados da tabela,
também verificaria os parâmetros e headers necessários do endpoint, caso existam.

Durante a minha investigação, eu pesquisaria as causas do erro 403. Neste caso, trata-se muito provavelmente do espaçamento de tempo das requisições,
pois estão muito frequentes em um curto periodo de tempo. Com padrões repetitivos, o site bloqueia e impede ações, tratando como uma atividade suspeita. A resolução desse problema poderia ser diminuir a velocidade das requisições, colocando pausas usando time.sleep do python, de 1 segundo, 2 segundos ou até mais, variar o comportamento desses pedidos, comparar uma requisição do navegador com a do script usando DevTools e observaria a frequência das requisições.
