with open("input.txt") as arquivo:
    linhas = [linha.strip() for linha in arquivo if linha.strip()]

semente = linhas[0].split(":")[1].strip()
inicio = int(linhas[1].split(":")[1])
tamanho = int(linhas[2].split(":")[1])

texto = semente
passo = 1
while len(texto) < inicio - 1 + tamanho:
    trecho = texto[passo - 1:passo - 1 + passo]
    texto += trecho[::-1]
    passo += 1

print("resposta :", texto[inicio - 1:inicio - 1 + tamanho])