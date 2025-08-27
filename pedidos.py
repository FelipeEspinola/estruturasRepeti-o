#1. crie um programa que aceite pedidos de um e-commerce até q o cliente digite sair.
lista = ["Smartphone","SmartTV","Geladeira","videogame","Fogão","Relógio","Notebook"]
pedido = "" #string pq "sair" é um texto
print("Faça o seu pedido ou digite 'sair' para encerrar")

while pedido.lower() != 'sair':
    pedido = input("Digite um produto da lista:")
    if pedido in lista:
        print(f"{pedido} adicionado ao seu carrinho!")
    elif pedido.lower() == "sair":
        print("Pedido encerrado!")
    else:
        print("Esse produto não está na lista. Escolha outro:")