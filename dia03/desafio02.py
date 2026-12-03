with open("input.txt") as arquivo:
    mapa = [linha.strip() for linha in arquivo if linha.strip()]

arvores = set()
for l in range(len(mapa)):
    for c in range(len(mapa[l])):
        if mapa[l][c] == "#":
            arvores.add((l, c))

contagem = 0
for l1, c1 in arvores:
    for l2, c2 in arvores:
        if (l1, c1) != (l2, c2):
            dl = l2 - l1
            dc = c2 - c1
            if (l2 - dc, c2 + dl) in arvores and (l1 - dc, c1 + dl) in arvores:
                contagem += 1

print("resposta :", contagem // 4)