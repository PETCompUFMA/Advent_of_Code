import heapq
from collections import deque
from itertools import combinations

direcoes = ((-1, 0), (1, 0), (0, -1), (0, 1))


def achar_robos(mapa):
    visto = {}
    areas = []
    for l in range(len(mapa)):
        for c in range(len(mapa[0])):
            if mapa[l][c] != "#" and (l, c) not in visto:
                celulas = []
                fila = deque([(l, c)])
                visto[(l, c)] = len(areas)
                while fila:
                    x, y = fila.popleft()
                    celulas.append((x, y))
                    for dx, dy in direcoes:
                        vizinha = (x + dx, y + dy)
                        if mapa[vizinha[0]][vizinha[1]] != "#" and vizinha not in visto:
                            visto[vizinha] = len(areas)
                            fila.append(vizinha)
                areas.append(celulas)
    robos = []
    for celulas in areas:
        indice = {pos: i for i, pos in enumerate(celulas)}
        movimentos = []
        for dx, dy in direcoes:
            tabela = []
            for x, y in celulas:
                destino = (x + dx, y + dy)
                if destino in indice:
                    tabela.append(indice[destino])
                else:
                    tabela.append(indice[(x, y)])
            movimentos.append(tabela)
        inicio = [indice[p] for p in celulas if mapa[p[0]][p[1]] == "@"][0]
        abrigo = [indice[p] for p in celulas if mapa[p[0]][p[1]] == "S"][0]
        robos.append((len(celulas), movimentos, inicio, abrigo))
    return robos


def distancias_do_grupo(robos, grupo):
    pesos = []
    total = 1
    for i in reversed(grupo):
        pesos.append(total)
        total *= robos[i][0]
    pesos.reverse()

    def codificar(posicoes):
        return sum(p * peso for p, peso in zip(posicoes, pesos))

    def decodificar(numero):
        posicoes = []
        for peso in pesos:
            posicoes.append(numero // peso)
            numero %= peso
        return posicoes

    anteriores = [[] for _ in range(total)]
    for numero in range(total):
        posicoes = decodificar(numero)
        for d in range(4):
            novo = codificar([robos[i][1][d][p] for i, p in zip(grupo, posicoes)])
            anteriores[novo].append(numero)

    meta = codificar([robos[i][3] for i in grupo])
    dist = [-1] * total
    dist[meta] = 0
    fila = deque([meta])
    while fila:
        atual = fila.popleft()
        for anterior in anteriores[atual]:
            if dist[anterior] < 0:
                dist[anterior] = dist[atual] + 1
                fila.append(anterior)
    return pesos, dist


def menor_sequencia(robos):
    tamanho_grupo = min(3, len(robos))
    tabelas = []
    for grupo in combinations(range(len(robos)), tamanho_grupo):
        pesos, dist = distancias_do_grupo(robos, grupo)
        tabelas.append((grupo, pesos, dist))

    def estimativa(estado):
        maior = 0
        for grupo, pesos, dist in tabelas:
            numero = sum(estado[i] * peso for i, peso in zip(grupo, pesos))
            if dist[numero] < 0:
                return 10 ** 9
            if dist[numero] > maior:
                maior = dist[numero]
        return maior

    inicio = tuple(r[2] for r in robos)
    meta = tuple(r[3] for r in robos)
    fila = [(estimativa(inicio), 0, inicio)]
    melhor = {inicio: 0}
    while fila:
        _, menos_passos, estado = heapq.heappop(fila)
        passos = -menos_passos
        if melhor[estado] < passos:
            continue
        if estado == meta:
            return passos
        for d in range(4):
            novo = tuple(robos[i][1][d][p] for i, p in enumerate(estado))
            if novo not in melhor or passos + 1 < melhor[novo]:
                melhor[novo] = passos + 1
                heapq.heappush(fila, (passos + 1 + estimativa(novo), -(passos + 1), novo))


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
    produto *= menor_sequencia(achar_robos(mapa))

print("resposta :", produto)