nome = "???"
nomes = []
while nome != "":
    nome = input("Qual nome quer adicionar? (Para parar, entre um nome em branco.)")
    if nome != "":
        nomes.append(nome)
    continue

print(nomes[::-1])

