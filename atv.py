# Lista de exemplo
lista = [5, 2, 9, 1, 7]

#6 
print("6 - Comprimento da lista:", len(lista))

# 7 
print("7 - Soma dos elementos da lista:", sum(lista))

# 8 
lista_ordenada = sorted(lista)
print("8 - Lista ordenada:", lista_ordenada)

# 9
lista_invertida = list(reversed(lista))
print("9 - Lista invertida:", lista_invertida)

# 10 
lista1 = [1, 3, 5]
lista2 = [2, 4, 6]
lista_mesclada = lista1 + lista2
print("10 - Lista mesclada:", lista_mesclada)

# 11 
numero = int(input("11 - Digite um número para verificar se está na lista: "))

if numero in lista:
    print("O número está na lista!")
else:
    print("O número NÃO está na lista!")
