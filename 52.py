# Peça a quantidade q (q>0). Leia q inteiros e armazene em uma lista.
# Exiba: maior, menor, média com 2 casas, quantos pares e quantos ímpares.
# Ex.: [5, 2, 9, 2] → maior=9, menor=2, média=4.50, pares=2, ímpares=2.
# Pedir a quantidade de números (q > 0)
q = int(input("Digite a quantidade de números (q > 0): "))

while q <= 0:
    print("A quantidade deve ser maior que zero!")
    q = int(input("Digite a quantidade de números (q > 0): "))

numeros = []
for i in range(q):
    numero = int(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

maior = max(numeros)
menor = min(numeros)

media = sum(numeros) / q

pares = 0
impares = 0

for num in numeros:
    if num % 2 == 0:
        pares +=1
    else:
        impares += 1


print(f"""""\nLista: {numeros}"
Maior = {maior}
Menor = {menor}
Média = {media:.2f}
Pares = {pares}
Ímpares = {impares}""")