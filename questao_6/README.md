# Questao 6 - Consulta INMET (Temperatura e Umidade)

Este projeto consulta dados de **Temperatura** e **Umidade** do INMET para um **municipio** e uma **UF**, via automacao web (Selenium).

## Requisitos

- Python 3.x
- Google Chrome instalado (o Selenium controla o navegador em modo *headless*)

## Instalacao

1. Abra o PowerShell na pasta `questao_6`:

```powershell
cd "C:\Users\Admin\Documents\processeletivo\questao_6"
```

2. Crie e ative um ambiente virtual (recomendado):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Instale as dependencias:

```powershell
pip install -r requirements.txt
```

## Executar

1. Rode o programa:

```powershell
python main.py
```

2. Siga as instrucoes no terminal:

- Informe o `municipio`
- Informe a sigla da `UF` (2 letras, ex: `SP`, `AM`, `PR`)
- O programa vai buscar os dados no INMET e imprimir o resultado

3. Para consultar outra cidade, responda `s` quando perguntado.

## Observacoes importantes (Selenium)

- O Selenium abre o site do INMET (portal) e extrai os valores da pagina.
- Se o ChromeDriver nao for encontrado automaticamente, pode ser necessario garantir que o Chrome/driver estejam disponiveis no PATH (dependendo do seu ambiente).

## Saida esperada

A funcao retorna um dicionario no formato:

```text
{ "HH:MM": (temperatura_em_C, umidade_em_percent) }
```

## Arquivos principais

- `main.py`: interface de linha de comando (input/validacao/loop)
- `webscrape_dados_inmet.py`: funcao de captura dos dados no INMET
- `requirements.txt`: dependencias do projeto

