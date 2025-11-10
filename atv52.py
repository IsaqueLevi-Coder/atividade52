# Peça a quantidade q (q>0). Leia q inteiros e armazene em uma lista.
# Exiba: maior, menor, média com 2 casas, quantos pares e quantos ímpares.
# Ex.: [5, 2, 9, 2] → maior=9, menor=2, média=4.50, pares=2, ímpares=2.

lista =  []
q = int(input("Insira a quantidade de inteiros: "))
pares = []
impares = []

for i in range(q):
    inteiro = int(input("Insira um número inteiro: "))
    lista.append(inteiro)
    lista.sort()
    med = (sum(lista))/3
    if inteiro % 2 == 0:
        pares.append(inteiro)
    else:
        impares.append(inteiro)

print(f"em {lista} {lista[0]} = menor, {lista[q-1]} = maior, média = {med:.2f}, pares =  {len(pares)}, ímpares = {len(impares)} ")