produtos = []

def adicionar_produto(nome, preco, estoque):
    produto = {"nome": nome, "preco": preco, "estoque": estoque}
    produtos.append(produto)
    print(f"Produto '{nome}' adicionado.")

def buscar_produto(nome):
    for p in produtos:
        if p["nome"] == nome:
            return p
    return None

def listar_abaixo_do_estoque(minimo):
    resultado = []
    for p in produtos:
        if p["estoque"] < minimo:
            resultado.append(p)
    return resultado


adicionar_produto("Teclado", 250.0, 10)
adicionar_produto("Mouse", 120.0, 3)
adicionar_produto("Monitor", 1500.0, 0)
print(buscar_produto("Mouse"))
print(listar_abaixo_do_estoque(5))
