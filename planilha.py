import pandas as pd

PLANILHA_1 = r""#local da planilha

planhilha = pd.read_excel(PLANILHA_1,sheet_name=None)#le a planilha, na parte de inventario neste caso, e a 1 linha conta como read
aba1 = planhilha["nome da aba da planilha"]
sla = aba1.at[1,'colu']#valor da planilha na aba1 na linha 1 na coluna de nome colu

ola = [[1,2,3],[1,2,3],[1,2,3]]
df = pd.DataFrame(ola)
with pd.ExcelWriter('relatorio_geral.xlsx') as writer:
    df.to_excel(writer, sheet_name='total',header=False, index=False)