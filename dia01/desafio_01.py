
with open("input.txt") as arquivo:
    ids = [linha.strip() for linha in arquivo if linha.strip()]

contagem = {}
for id_ in ids:
    if id_ in contagem:
        contagem[id_] += 1
    else:
        contagem[id_] = 1


ordenados = sorted(contagem.items(), key=lambda par: par[1], reverse=True)

tres_mais_comuns = ordenados[:3]
resultado = 1
for id_, quantidade in tres_mais_comuns:
    resultado *= int(id_)

print("Os 3 mais comuns:", tres_mais_comuns)
print("Resposta:", resultado)