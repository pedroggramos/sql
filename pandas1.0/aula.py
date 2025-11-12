# SQL SERVER

import pandas as pd

# import pyodbc
# import warnings

# warnings.filterwarnings("ignore", category=UserWarning)

# server = r'PEDRORAMOS-DESK\SQLEXPRESS'
# database = 'aulaPython1'

# cnxn = pyodbc.connect('DRIVER={SQL Server}; SERVER='+server+';DATABASE='+database)#+';UID='+username+';PWD='+password)
# cursor = cnxn.cursor()

# query = "SELECT * FROM estudantes"
# df_sql = pd.read_sql(query, cnxn)

import pandas as pd

# import pyodbc
# import warnings

# warnings.filterwarnings("ignore", category=UserWarning)

# server = r'PEDRORAMOS-DESK\SQLEXPRESS'
# database = 'aulaPython1'

# cnxn = pyodbc.connect('DRIVER={SQL Server}; SERVER='+server+';DATABASE='+database)#+';UID='+username+';PWD='+password)
# cursor = cnxn.cursor()

# query = "SELECT * FROM estudantes"
# df_sql = pd.read_sql(query, cnxn)

# # print(df_sql.head())
# print(df_sql.to_string(index=False))

# Excel #pip install openpyxl ---------------------------------------------------

# df_excel = pd.read_excel('C:\\Users\\pege1\\Documents\\PowerBIDSA\\mini-projeto4\\dataset.xlsx')
# print(df_excel)

# df_contabeis = pd.read_excel('C:\\Users\\pege1\\Documents\\PowerBIDSA\\lab3\\Dataset.xlsx', sheet_name=None) # sheet_name=None
# print(df_contabeis)

caminho = 'C:\\Users\\pege1\\Documents\\PowerBIDSA\\lab3\\Dataset.xlsx'

planilhas = ['DadosContabeis', 'PlanoContas']
df_dict = pd.read_excel(caminho, sheet_name=planilhas)

#Extrair cada dataframe do dicionário

df_contabeis = df_dict['DadosContabeis']
df_plano =  df_dict['PlanoContas']

# print("------- Dados Contábeis -------")
# print(df_contabeis.head())

# print('----Plano de Contas ------')
# print(df_plano.head())

df_completo = pd.merge(df_contabeis, df_plano, left_on='ID_Conta', right_on='ID_Conta', how='inner')
print(df_completo.head())

# df_completo.to_excel('C:\\Users\\pege1\\Documents\\PowerBIDSA\\lab3\\Merge.xlsx',
#                      index=False,
#                      sheet_name='Merge'
#     )

# OU Atualizar o DataSet

from openpyxl import load_workbook

arquivo = 'C:\\Users\\pege1\\Documents\\PowerBIDSA\\lab3\\Dataset.xlsx'

with pd.ExcelWriter(arquivo, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
    df_completo.to_excel(writer, sheet_name='Consolidado', index=False)