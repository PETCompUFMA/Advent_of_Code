with open("input.txt") as arquivo:
    linhas = [linha.strip() for linha in arquivo if linha.strip()]

vizinhos = {}
for linha in linhas:
    luz, ligadas = linha.split("-")
    for outra in ligadas.split(","):
        vizinhos.setdefault(luz, set()).add(outra)
        vizinhos.setdefault(outra, set()).add(luz)

cantos = [luz for luz in vizinhos if len(vizinhos[luz]) == 2]


def distancias(origem):
    dist = {origem: 0}
    fila = [origem]
    for atual in fila:
        for vizinha in vizinhos[atual]:
            if vizinha not in dist:
                dist[vizinha] = dist[atual] + 1
                fila.append(vizinha)
    return dist


todas = [distancias(canto) for canto in cantos]

centro = None
menor = None
for luz in vizinhos:
    pior = max(dist[luz] for dist in todas)
    if menor is None or pior < menor:
        menor = pior
        centro = luz

print("resposta :", centro)