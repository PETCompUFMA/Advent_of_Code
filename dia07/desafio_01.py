def metade(a, b):
    valor = (a + b) / 2
    if valor == int(valor):
        return int(valor)
    return valor


with open("input.txt") as arquivo:
    linhas = [linha.strip() for linha in arquivo if linha.strip()]

regras = {}
for linha in linhas:
    palavras = linha.split()
    nome = palavras[0]
    if palavras[2] == "at":
        x, y = palavras[3].split(",")
        regras[nome] = ("fixo", int(x), int(y))
    elif palavras[2] == "between":
        regras[nome] = ("meio", palavras[3], palavras[5])
    else:
        dx, dy = palavras[2].split(",")
        regras[nome] = ("deslocamento", int(dx), int(dy), palavras[4])

posicoes = {}
mudou = True

while "SHOVEL" not in posicoes and mudou:
    mudou = False
    for nome, regra in regras.items():
        if nome in posicoes:
            continue
        if regra[0] == "fixo":
            posicoes[nome] = (regra[1], regra[2])
            mudou = True
        elif regra[0] == "meio":
            if regra[1] in posicoes and regra[2] in posicoes:
                x1, y1 = posicoes[regra[1]]
                x2, y2 = posicoes[regra[2]]
                posicoes[nome] = (metade(x1, x2), metade(y1, y2))
                mudou = True
        else:
            if regra[3] in posicoes:
                x, y = posicoes[regra[3]]
                posicoes[nome] = (x + regra[1], y + regra[2])
                mudou = True

x, y = posicoes["SHOVEL"]
print("resposta :", str(x) + "," + str(y))