from math import isqrt

with open("input.txt") as arquivo:
    linhas = [linha.strip() for linha in arquivo if linha.strip()]

semente = linhas[0].split(":")[1].strip()
inicio = int(linhas[1].split(":")[1]) + 100000000000000
tamanho = int(linhas[2].split(":")[1])


def letra(posicao):
    while posicao > len(semente):
        faltam = posicao - len(semente)
        passo = (isqrt(8 * faltam + 1) - 1) // 2
        while passo * (passo + 1) // 2 < faltam:
            passo += 1
        antes = len(semente) + passo * (passo - 1) // 2
        indice = posicao - antes
        posicao = 2 * passo - indice
    return semente[posicao - 1]


senha = ""
for posicao in range(inicio, inicio + tamanho):
    senha += letra(posicao)

print("resposta :", senha)