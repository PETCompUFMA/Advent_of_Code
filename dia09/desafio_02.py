import sys

sys.setrecursionlimit(100000)

direcoes = {"c": (-1, 0), "b": (1, 0), "e": (0, -1), "d": (0, 1)}
formas = {
    "|": ("c", "b"),
    "-": ("e", "d"),
    "F": ("b", "d"),
    "7": ("b", "e"),
    "L": ("c", "d"),
    "J": ("c", "e"),
}
tempos = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

with open("input.txt") as arquivo:
    mapa = [linha.strip() for linha in arquivo if linha.strip()]

linhas = len(mapa)
colunas = len(mapa[0])

celulas = set()
for l in range(linhas):
    for c in range(colunas):
        if mapa[l][c] != "#":
            celulas.add((l, c))
total_celulas = len(celulas)


def vizinhas(pos):
    resultado = []
    for dl, dc in direcoes.values():
        outra = (pos[0] + dl, pos[1] + dc)
        if outra in celulas:
            resultado.append(outra)
    return resultado


def aresta(a, b):
    if a < b:
        return (a, b)
    return (b, a)


class Estado:
    def __init__(self):
        self.arestas = {}
        self.grau = {}
        self.extremo = {}
        self.tamanho = {}
        self.fechou = False

    def copiar(self):
        novo = Estado()
        novo.arestas = dict(self.arestas)
        novo.grau = dict(self.grau)
        novo.extremo = dict(self.extremo)
        novo.tamanho = dict(self.tamanho)
        novo.fechou = self.fechou
        return novo


def usar(estado, a, b, fila):
    e = aresta(a, b)
    if estado.arestas[e] == -1:
        return False
    if estado.arestas[e] == 1:
        return True
    estado.arestas[e] = 1
    estado.grau[a] += 1
    estado.grau[b] += 1
    if estado.grau[a] > 2 or estado.grau[b] > 2:
        return False
    ea = estado.extremo[a]
    eb = estado.extremo[b]
    if ea == b:
        if estado.tamanho[a] != total_celulas:
            return False
        estado.fechou = True
    else:
        novo_tamanho = estado.tamanho[a] + estado.tamanho[b]
        estado.extremo[ea] = eb
        estado.extremo[eb] = ea
        estado.tamanho[ea] = novo_tamanho
        estado.tamanho[eb] = novo_tamanho
        if novo_tamanho < total_celulas:
            f = aresta(ea, eb)
            if f in estado.arestas and estado.arestas[f] == 0:
                estado.arestas[f] = -1
                fila.append(ea)
                fila.append(eb)
    fila.append(a)
    fila.append(b)
    return True


def excluir(estado, a, b, fila):
    e = aresta(a, b)
    if estado.arestas[e] == 1:
        return False
    if estado.arestas[e] == 0:
        estado.arestas[e] = -1
        fila.append(a)
        fila.append(b)
    return True


def propagar(estado, fila):
    while fila:
        v = fila.pop()
        usadas = estado.grau[v]
        if usadas > 2:
            return False
        desconhecidas = [w for w in vizinhas(v) if estado.arestas[aresta(v, w)] == 0]
        if usadas == 2:
            for w in desconhecidas:
                if not excluir(estado, v, w, fila):
                    return False
        elif usadas + len(desconhecidas) < 2:
            return False
        elif usadas + len(desconhecidas) == 2:
            for w in desconhecidas:
                if not usar(estado, v, w, fila):
                    return False
    return True


def resolver(estado, fila):
    if not propagar(estado, fila):
        return None
    for e, valor in estado.arestas.items():
        if valor == 0:
            for escolha in (1, -1):
                tentativa = estado.copiar()
                nova_fila = []
                a, b = e
                if escolha == 1:
                    ok = usar(tentativa, a, b, nova_fila)
                else:
                    ok = excluir(tentativa, a, b, nova_fila)
                if ok:
                    solucao = resolver(tentativa, nova_fila)
                    if solucao is not None:
                        return solucao
            return None
    if estado.fechou:
        return estado
    return None


estado = Estado()
for pos in celulas:
    estado.grau[pos] = 0
    estado.extremo[pos] = pos
    estado.tamanho[pos] = 1
    for w in vizinhas(pos):
        estado.arestas[aresta(pos, w)] = 0

fila = []
valido = True
for pos in celulas:
    simbolo = mapa[pos[0]][pos[1]]
    if simbolo == ".":
        continue
    ligadas = formas[simbolo]
    for lado, (dl, dc) in direcoes.items():
        outra = (pos[0] + dl, pos[1] + dc)
        if lado in ligadas:
            if outra not in celulas:
                valido = False
            elif not usar(estado, pos, outra, fila):
                valido = False
        elif outra in celulas:
            if not excluir(estado, pos, outra, fila):
                valido = False
    fila.append(pos)

solucao = resolver(estado, fila) if valido else None

total = 0
for (l, c) in celulas:
    lados = []
    for lado, (dl, dc) in direcoes.items():
        outra = (l + dl, c + dc)
        if outra in celulas and solucao.arestas[aresta((l, c), outra)] == 1:
            lados.append(lado)
    for forma, ligadas in formas.items():
        if set(ligadas) == set(lados):
            total += tempos[forma] * (1 + l + 1000 * c)

print("resposta :", total)