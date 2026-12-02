# Dia 2: Terras agrícolas fulminantes

Resolução em **Python** dos dois desafios do Dia 2. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

Um robô segue pontos de referência coloridos que se repetem sempre na mesma ordem, em um ciclo de 6 cores:

```
r  o  y  g  b  v
```

(vermelho, laranja, amarelo, verde, azul, violeta). O robô começa em um ponto vermelho. O seu input é o **programa do robô**: uma sequência de letras, em que cada letra diz para qual cor ele deve ir em seguida. Ele sempre anda até o **próximo** ponto daquela cor, e a distância é quantos pontos ele avança. Se já estiver na cor pedida, ele dá a volta completa: distância **6**.

| Desafio | Pedido |
|---|---|
| **1** | Somar a distância total que o robô percorre, seguindo o programa **na ordem original** |
| **2** | **Reorganizar** as letras do programa para que cada passo seja o mais longo possível, e somar a distância total |

**Exemplos do enunciado:**

| Desafio | Programa | Resultado |
|---|---|---|
| 1 | `obbvb` | 16 |
| 1 | `roygbv` | 11 |
| 1 | `vbgyor` | 30 |
| 1 | `vvvvvv` | 35 |
| 2 | `rybryb` (vira `rrbbyy`) | 32 |
| 2 | `vrvbvg` | 33 |
| 2 | `groovyyoyo` | 55 |
| 2 | `roygbvroygbvroygbv` | 103 |

## Desafio 1: andar ponto a ponto

A ideia é **simular o robô andando**, um ponto de cada vez, e contar cada passo.

```python
sequencia = "roygbv"

with open("input.txt") as arquivo:
    entrada = arquivo.read().strip()

distancia = 0
index_sequencia = 1
index_entrada = 0

while True:
    distancia+=1
    if(sequencia[index_sequencia] == entrada[index_entrada]):
        index_entrada+=1
    
    if(index_entrada==len(entrada)):
        break
    
    index_sequencia = (index_sequencia+1) % 6 

print("resposta :", distancia)
```

**Passo a passo:**

1. `sequencia` guarda o ciclo de cores. `entrada` é o programa lido do `input.txt` (o `strip()` tira espaços e quebras de linha).
2. Duas posições controlam tudo:
   - `index_sequencia` é o ponto do ciclo em que o robô está a olhar. Começa em `1`, porque o robô sai do vermelho (posição 0) e o primeiro ponto à frente é o laranja.
   - `index_entrada` é a instrução do programa que o robô quer cumprir agora. Começa em `0`.
3. A cada volta do `while`, o robô avança **um ponto**, então somamos `1` à `distancia`.
4. Se a cor desse ponto é a que a instrução pede, ele **cumpriu a instrução** e passamos para a próxima (`index_entrada += 1`).
5. Quando todas as instruções foram cumpridas (`index_entrada == len(entrada)`), paramos e imprimimos a distância.
6. Se não terminou, o robô vai para o próximo ponto do ciclo. O `% 6` faz o ciclo voltar ao `r` depois do `v`.

Quando a instrução pede a cor em que o robô acabou de chegar, ele não fica parado: o próximo passo já anda para o ponto seguinte, e só encontra aquela cor de novo depois de dar a volta, o que dá a distância 6.

## Desafio 2: reorganizar para andar o máximo

A regra dos elfos é **gulosa**: a cada passo, entre as instruções que ainda sobraram, escolher a que faz o robô andar **mais longe**. Como a ordem das letras deixa de importar, só interessa **quantas** de cada cor existem.

```python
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
```

**Passo a passo:**

1. Cada cor tem uma posição no ciclo: `r`=0, `o`=1, `y`=2, `g`=3, `b`=4, `v`=5. O robô começa na posição `0`.
2. O dicionário `restantes` guarda quantas instruções de cada cor ainda faltam usar (`entrada.count(cor)`).
3. O laço principal roda uma vez para cada letra do programa. Em cada rodada, olha todas as cores que ainda têm instruções e calcula a distância que o robô andaria até cada uma: `(posição da cor - posicao) % 6`, ou `6` se o resultado for `0`.
4. Escolhe a cor com a **maior distância**. Como a distância identifica a cor de forma única, não há empate.
5. Gasta uma instrução dessa cor, soma a distância ao total e move o robô para lá.

## Como rodar

1. Baixe o **seu input** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia02`).
3. Abra o terminal nesta pasta e rode:

```
python desafio_01.py
python desafio_02.py
```

4. Copie o número que aparecer em `resposta :` e envie no site.

## Observações

- Cada conta recebe um **input diferente**, então a resposta final é diferente para cada pessoa. O que vale para todos é o código.
- O `input.txt` não é publicado neste repositório, conforme o pedido do Advent of Code.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `desafio_01.py` | Solução do Desafio 1 (simula o robô ponto a ponto) |
| `desafio_02.py` | Solução do Desafio 2 (programa reorganizado para andar o máximo) |