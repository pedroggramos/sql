from openpyxl import load_workbook

arquivo = 'C:\\Users\\pege1\\Documents\\PowerBIDSA\\lab3\\Dataset.xlsx'

with pd.ExcelWriter(arquivo, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
    df_completo.to_excel(writer, sheet_name='Consolidado', index=False)