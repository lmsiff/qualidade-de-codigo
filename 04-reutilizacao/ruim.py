import smtplib

vendas = [("Produto A", 100), ("Produto B", 200)]
corpo_vendas = "Relatório de Vendas\n"
corpo_vendas += "=" * 30 + "\n"
for nome, valor in vendas:
    corpo_vendas += f"{nome}: R$ {valor:.2f}\n"
total_vendas = sum(v for _, v in vendas)
corpo_vendas += f"Total: R$ {total_vendas:.2f}\n"

servidor = smtplib.SMTP("smtp.empresa.com", 587)
servidor.login("user@empresa.com", "senha123")
servidor.sendmail("user@empresa.com", "gestor@empresa.com", corpo_vendas)
servidor.quit()

estoque = [("Produto A", 50), ("Produto B", 0)]
corpo_estoque = "Relatório de Estoque\n"
corpo_estoque += "=" * 30 + "\n"
for nome, qtd in estoque:
    corpo_estoque += f"{nome}: {qtd} unidades\n"
total_estoque = sum(q for _, q in estoque)
corpo_estoque += f"Total: {total_estoque} unidades\n"

servidor2 = smtplib.SMTP("smtp.empresa.com", 587)
servidor2.login("user@empresa.com", "senha123")
servidor2.sendmail("user@empresa.com", "gestor@empresa.com", corpo_estoque)
servidor2.quit()
