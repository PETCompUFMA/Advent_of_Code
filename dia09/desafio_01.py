direcoes = {"c": (-1, 0), "b": (1, 0), "e": (0, -1), "d": (0, 1)}
oposto = {"c": "b", "b": "c", "e": "d", "d": "e"}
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

candidatos = {}
for l in range(linhas):
    for c in range(colunas):
        simbolo = mapa[l][c]
        if simbolo == ".":
            candidatos[(l, c)] = set(formas)
        elif simbolo == "#":
            candidatos[(l, c)] = set()
        else:
            candidatos[(l, c)] = {simbolo}


def valida(l, c, forma):
    for lado, (dl, dc) in direcoes.items():
        vizinha = (l + dl, c + dc)
        liga = lado in formas[forma]
        if vizinha not in candidatos:
            if liga:
                return False
            continue
        volta = oposto[lado]
        opcoes = candidatos[vizinha]
        if liga:
            if not any(volta in formas[f] for f in opcoes):
                return False
        else:
            if opcoes and not any(volta not in formas[f] for f in opcoes):
                return False
    return True


pendentes = [pos for pos, opcoes in candidatos.items() if len(opcoes) > 1]

while pendentes:
    l, c = pendentes.pop()
    atuais = candidatos[(l, c)]
    novos = {f for f in atuais if valida(l, c, f)}
    if novos != atuais:
        candidatos[(l, c)] = novos
        for dl, dc in direcoes.values():
            vizinha = (l + dl, c + dc)
            if vizinha in candidatos and len(candidatos[vizinha]) > 1:
                pendentes.append(vizinha)

total = 0
for (l, c), opcoes in candidatos.items():
    if len(opcoes) == 1:
        forma = next(iter(opcoes))
        total += tempos[forma] * (1 + l + 1000 * c)

print("resposta :", total)