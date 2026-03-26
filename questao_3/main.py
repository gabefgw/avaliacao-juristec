import pandas as pd
import dados
import os

dataframe = pd.DataFrame(dados.dados_extraidos)

#Remove valores nulos
dataframe = dataframe.dropna(subset=['id_processo'])

#Preenche valores nulos
dataframe['id_processo'] = dataframe['id_processo'].fillna(0)

#Converte para tipo inteiro
dataframe['id_processo'] = dataframe['id_processo'].astype(int)

#Formata valores
dataframe['valor_causa'] = (
    dataframe['valor_causa']
    .str.replace('R$', '', regex=False)
    .str.replace(',', '.', regex=False)
    .str.replace('.00', '')
    .str.replace('.', '')
)
dataframe['valor_causa'] = dataframe['valor_causa'].fillna(0)
dataframe["valor_causa"] = pd.to_numeric(dataframe["valor_causa"], errors="coerce")

#Capitaliza a primeira letra de status
dataframe['status'] = dataframe['status'].str.capitalize()

#Cria tabela .csv e printa no terminal após criado.
este_script = os.path.dirname(os.path.abspath(__file__))
path_csv = os.path.join(este_script, 'data_frame.csv')

dataframe.to_csv(path_csv, index=False)
dataframe_lido = pd.read_csv(path_csv)
print(dataframe_lido)
