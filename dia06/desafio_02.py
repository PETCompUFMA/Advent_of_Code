ancoras = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
alvo = "2026"

with open("input.txt") as arquivo:
    linhas = [linha.strip() for linha in arquivo if linha.strip()]

vizinhos = {}
for linha in linhas:
    luz, ligadas = linha.split("-")
    for outra in ligadas.split(","):
        vizinhos.setdefault(luz, set()).add(outra)
        vizinhos.setdefault(outra, set()).add(luz)


def distancias(origem):
    dist = {origem: 0}
    fila = [origem]
    for atual in fila:
        for vizinha in vizinhos[atual]:
            if vizinha not in dist:
                dist[vizinha] = dist[atual] + 1
                fila.append(vizinha)
    return dist


lado = round(len(vizinhos) ** 0.5)
cantos = [luz for luz in vizinhos if len(vizinhos[luz]) == 2]

canto_a = cantos[0]
dist_a = distancias(canto_a)
canto_b = [canto for canto in cantos if dist_a[canto] == lado - 1][0]
dist_b = distancias(canto_b)

local = {}
for luz in vizinhos:
    linha = (dist_a[luz] + dist_b[luz] - (lado - 1)) // 2
    coluna = (dist_a[luz] - dist_b[luz] + (lado - 1)) // 2
    local[luz] = (linha, coluna)


def posicao(luz, trocar, sinal_x, sinal_y):
    u, v = local[luz]
    if trocar:
        u, v = v, u
    return sinal_x * u, sinal_y * v


resposta = None
for trocar in (False, True):
    for sinal_x in (1, -1):
        for sinal_y in (1, -1):
            x1, y1 = posicao("1", trocar, sinal_x, sinal_y)
            desloc_x = ancoras["1"][0] - x1
            desloc_y = ancoras["1"][1] - y1
            confere = True
            for luz in ancoras:
                x, y = posicao(luz, trocar, sinal_x, sinal_y)
                if (x + desloc_x, y + desloc_y) != ancoras[luz]:
                    confere = False
            if confere and resposta is None:
                x, y = posicao(alvo, trocar, sinal_x, sinal_y)
                resposta = (x + desloc_x, y + desloc_y)

print("resposta :", str(resposta[0]) + "," + str(resposta[1]))