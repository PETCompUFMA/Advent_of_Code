sequencia = "roygbv"

with open("input.txt") as arquivo:
    entrada = arquivo.read().strip()

restantes = {}
for cor in sequencia:
    restantes[cor] = entrada.count(cor)

distancia = 0
posicao = 0

for _ in range(len(entrada)):
    melhor_cor = ""
    melhor_passos = 0
    for cor in sequencia:
        if restantes[cor] > 0:
            passos = (sequencia.index(cor) - posicao) % 6
            if passos == 0:
                passos = 6
            if passos > melhor_passos:
                melhor_passos = passos
                melhor_cor = cor
    restantes[melhor_cor] -= 1
    distancia += melhor_passos
    posicao = sequencia.index(melhor_cor)

print("resposta :", distancia)