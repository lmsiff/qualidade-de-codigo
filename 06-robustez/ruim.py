import csv

def processar_vendas(caminho):
    arquivo = open(caminho)
    leitor = csv.DictReader(arquivo)
    total = 0
    for linha in leitor:
        total += float(linha["valor"])
    arquivo.close()
    return total

resultado = processar_vendas("vendas.csv")
print(f"Total: {resultado}")
