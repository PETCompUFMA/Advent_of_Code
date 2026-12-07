
with open("input.txt") as arquivo:
    linhas = [linha.split() for linha in arquivo if linha.strip()]

equacoes = []
nomes = set()

for p in linhas:
    a = p[0]
    nomes.add(a)

    if p[2] == "at":
        x, y = map(int, p[3].split(","))
        equacoes.append(({a: 1}, x, y))

    elif p[2] == "between":
        b, c = p[3], p[5]
        nomes.update((b, c))

        d = {a: 2}
        d[b] = d.get(b, 0) - 1
        d[c] = d.get(c, 0) - 1

        equacoes.append((d, 0, 0))

    else:
        dx, dy = map(int, p[2].split(","))
        b = p[4]
        nomes.add(b)

        equacoes.append(({a: 1, b: -1}, dx, dy))


ordem = sorted(nomes)
indice = {nome: i for i, nome in enumerate(ordem)}
n = len(ordem)


def resolver(eixo):
    R = []
    B = []

    for d, x, y in equacoes:
        R.append({indice[k]: float(v) for k, v in d.items() if v})
        B.append(float(x if eixo == 0 else y))

    ativas = set(range(len(R)))
    colunas = [set() for _ in range(n)]

    for i, linha in enumerate(R):
        for j in linha:
            colunas[j].add(i)

    pivots = []

    while True:
        melhor = None

        for j in range(n):
            candidatas = colunas[j] & ativas

            if candidatas and (melhor is None or len(candidatas) < melhor[0]):
                melhor = (len(candidatas), j, candidatas)

        if melhor is None:
            break

        _, j, candidatas = melhor
        i = min(candidatas, key=lambda k: len(R[k]))
        pivo = R[i][j]

        for k in R[i]:
            R[i][k] /= pivo

        B[i] /= pivo

        for h in list(candidatas):
            if h == i:
                continue

            fator = R[h].get(j, 0)

            if fator:
                for k, v in R[i].items():
                    novo = R[h].get(k, 0) - fator * v

                    if abs(novo) < 1e-9:
                        if k in R[h]:
                            del R[h][k]
                            colunas[k].discard(h)
                    else:
                        if k not in R[h]:
                            colunas[k].add(h)

                        R[h][k] = novo

                B[h] -= fator * B[i]

        ativas.remove(i)
        pivots.append((j, i))

    valores = [0.0] * n

    for j, i in reversed(pivots):
        valores[j] = B[i] - sum(
            v * valores[k]
            for k, v in R[i].items()
            if k != j
        )

    return valores


x = resolver(0)
y = resolver(1)

alvo = indice["X"]

print("Resposta:", round(x[alvo]), ",", round(y[alvo]), sep="")
