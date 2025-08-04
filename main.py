nomes = []
for i in range(5):
    nome = input("Digite um nome: ")
    nomes.append(nome)

busca = input("QUal nome você busca? ")

if busca in nomes:
    pos =nomes.index(busca)
    print(f"{busca} encontrado na posição {pos}")
else:
    print("Nome não encontrado na lista")