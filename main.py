import numpy as np

entrada = "eduardo"
valor = 120932718

def algoritmo_hash(nome):
    hash_v = 0
    for letra in nome:
        hash_v += ord(letra) - ord('a') + 1
    print(hash_v)
    return hash_v

hash_key = algoritmo_hash(entrada)
hash_key = int(hash_key/10)

array = np.empty(10, dtype=list)
for i in range(array.shape[0]):
    array[i] = []

def adicionar_entrada(chave, valor, hash_k):
    array[hash_k].append((chave, valor))

def input_entrada():
    while True:
        entrada_in = input()
        if entrada_in == "sair":
            break
        valor_in = int(input())
        hash_v = int(algoritmo_hash(entrada_in)/10)
        adicionar_entrada(entrada_in, valor_in, hash_v)

input_entrada()

print(array)