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

visitados = {0}
pendentes = [0]

while pendentes:
    valor = pendentes.pop()
    for botao in botoes:
        novo = apertar(valor, botao)
        if novo <= 9999 and novo not in visitados:
            visitados.add(novo)
            pendentes.append(novo)

print("resposta :", sum(visitados))