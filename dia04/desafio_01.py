with open("input.txt") as arquivo:
    codigos = [linha.strip() for linha in arquivo if linha.strip()]

total = 0

for codigo in codigos:
    for tamanho in range(1, len(codigo) + 1):
        valido = True
        for inicio in range(tamanho):
            cores = set(codigo[inicio::tamanho]) - {"?"}
            if len(cores) > 1:
                valido = False
                break
        if valido:
            total += tamanho
            break

print("resposta :", total)