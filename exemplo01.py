# Listas 
# São variáveis compostas para armazenamento de mais infirmações por vez 
# É caracterizada no Python por []
# Por convenção usamos o nome das listas no plural. É opcional o prefixo "list", "lst"


list_meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho"]
# print(list_meses[0])    # primeiro 
# print(list_meses[-2])   # penúltimo...
# print(list_meses[1:4])  # Imprime do índice 1 até o 4-1 (não vai até o 4!)
# print(list[2:])         # Imprime do índice 2 até o final
print(list_meses[0:6:2])  # Pula um índice após o outro, de dois em dois 6-1
print(list_meses)