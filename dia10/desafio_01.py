from collections import deque

INFINITO = 10 ** 9


def distancias(mapa, origem):
    linhas = len(mapa)
    colunas = len(mapa[0])
    dist = {origem: 0}
    fila = deque([origem])
    while fila:
        l, c = fila.popleft()
        for dl, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nl, nc = l + dl, c + dc
            if 0 <= nl < linhas and 0 <= nc < colunas:
                if mapa[nl][nc] != "#" and (nl, nc) not in dist:
                    dist[(nl, nc)] = dist[(l, c)] + 1
                    fila.append((nl, nc))
    return dist


def menor_custo(custos):
    n = len(custos)
    m = len(custos[0])
    u = [0] * (n + 1)
    v = [0] * (m + 1)
    par = [0] * (m + 1)
    caminho = [0] * (m + 1)
    for i in range(1, n + 1):
        par[0] = i
        j0 = 0
        minimo = [INFINITO] * (m + 1)
        usado = [False] * (m + 1)
        while True:
            usado[j0] = True
            i0 = par[j0]
            delta = INFINITO
            j1 = 0
            for j in range(1, m + 1):
                if not usado[j]:
                    atual = custos[i0 - 1][j - 1] - u[i0] - v[j]
                    if atual < minimo[j]:
                        minimo[j] = atual
                        caminho[j] = j0
                    if minimo[j] < delta:
                        delta = minimo[j]
                        j1 = j
            for j in range(m + 1):
                if usado[j]:
                    u[par[j]] += delta
                    v[j] -= delta
                else:
                    minimo[j] -= delta
            j0 = j1
            if par[j0] == 0:
                break
        while True:
            j1 = caminho[j0]
            par[j0] = par[j1]
            j0 = j1
            if j0 == 0:
                break
    return -v[0]


with open("input.txt") as arquivo:
    linhas_arquivo = [linha.strip() for linha in arquivo]

regioes = []
atual = []
for linha in linhas_arquivo:
    if linha:
        atual.append(linha)
    elif atual:
        regioes.append(atual)
        atual = []
if atual:
    regioes.append(atual)

produto = 1
for mapa in regioes:
    robos = []
    abrigos = []
    for l in range(len(mapa)):
        for c in range(len(mapa[0])):
            if mapa[l][c] == "@":
                robos.append((l, c))
            elif mapa[l][c] == "S":
                abrigos.append((l, c))
    custos = []
    for robo in robos:
        dist = distancias(mapa, robo)
        custos.append([dist.get(abrigo, INFINITO // 1000) for abrigo in abrigos])
    produto *= menor_custo(custos)

print("resposta :", produto)