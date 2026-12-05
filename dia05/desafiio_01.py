def apertar(valor, botao):
    if botao == "oct":
        return int(oct(valor)[2:])
    if botao == "bksp":
        return valor // 10
    if botao[0] == "*":
        return valor * int(botao[1:])
    if botao[0] == "/":
        return valor // int(botao[1:])
    if "->" in botao:
        antigo, novo = botao.split("->")
        return int(str(valor).replace(antigo, novo))
    if valor == 0:
        return int(botao)
    return int(str(valor) + botao)


with open("input.txt") as arquivo:
    botoes = arquivo.read().replace("[", " ").replace("]", " ").split()

alcancaveis = {0}
atuais = {0}

for _ in range(3):
    proximos = set()
    for valor in atuais:
        for botao in botoes:
            proximos.add(apertar(valor, botao))
    alcancaveis |= proximos
    atuais = proximos

print("resposta :", sum(alcancaveis))