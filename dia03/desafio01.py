with open("input.txt") as arquivo:
    mapa = [linha.strip() for linha in arquivo if linha.strip()]

linhas = len(mapa)
colunas = len(mapa[0])
quadrados = 0

for l in range(linhas):
    for c in range(colunas):
        if mapa[l][c] == "#":
            lado = 1
            while l + lado < linhas and c + lado < colunas:
                if mapa[l][c + lado] == "#" and mapa[l + lado][c] == "#" and mapa[l + lado][c + lado] == "#":
                    quadrados += 1
                lado += 1

print("resposta :", quadrados)