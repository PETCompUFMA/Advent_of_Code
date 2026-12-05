with open("input.txt") as arquivo:
    codigo = "".join(linha.strip() for linha in arquivo)

for tamanho in range(1, len(codigo) + 1):
    valido = True
    for inicio in range(tamanho):
        cores = set(codigo[inicio::tamanho]) - {"?"}
        if len(cores) > 1:
            valido = False
            break
    if valido:
        break

print("resposta :", tamanho)