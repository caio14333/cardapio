def carregar_cardapio():
    return [
        {"id": 1, "nome": "Hambúrguer", "preco": 12.5},
        {"id": 2, "nome": "Pizza", "preco": 30},
        {"id": 3, "nome": "Refrigerante", "preco": 5}
    ]

def exibir_cardapio(cardapio):
    print("\n--- CARDÁPIO ---")
    print("ID  Item           Preço")
    for item in cardapio:
        print(str(item["id"]) + "   " + item["nome"] + "       R$ " + str(item["preco"]))
    print()

def adicionar_pedido(cardapio, pedido):
    try:
        id_item = int(input("Digite o ID do item: "))
        quantidade = int(input("Digite a quantidade: "))
        item = None
        for i in cardapio:
            if i["id"] == id_item:
                item = i
                break
        if item:
            pedido.append({
                "item": item["nome"],
                "qtd": quantidade,
                "total": item["preco"] * quantidade
            })
            print(str(quantidade) + "x " + item["nome"] + " adicionado ao pedido.\n")
        else:
            print("Item não encontrado.\n")
    except:
        print("Entrada inválida.\n")

def exibir_pedido(pedido):
    print("\n--- PEDIDO ---")
    if len(pedido) == 0:
        print("Nenhum item no pedido.\n")
        return
    total = 0
    for p in pedido:
        print(str(p["qtd"]) + "x " + p["item"] + " - R$ " + str(p["total"]))
        total += p["total"]
    print("\nTotal da compra: R$ " + str(total) + "\n")

def remover_item(pedido):
    termo = input("Digite o nome do item a remover: ").strip().lower()
    removido = False
    for p in pedido[:]:
        if p["item"].lower() == termo:
            pedido.remove(p)
            print("Item '" + p["item"] + "' removido.\n")
            removido = True
    if not removido:
        print("Item não encontrado no pedido.\n")


