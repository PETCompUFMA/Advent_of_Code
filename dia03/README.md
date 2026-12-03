# Dia 3: Floresta Nebulosa

Resolução em **Python** dos dois desafios do Dia 3. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

O seu input é um **mapa** em forma de grade: `#` é uma árvore e `.` é chão. A tarefa é contar quantos **quadrados** têm uma árvore em cada um dos 4 cantos.

| Desafio | Pedido |
|---|---|
| **1** | Contar os quadrados **alinhados à grade** (lados na horizontal e na vertical) |
| **2** | Contar os quadrados em **qualquer rotação**, incluindo os inclinados |

**Exemplos do enunciado:**

| Desafio | Mapa | Quadrados |
|---|---|---|
| 1 | `#.#.#` / `.....` / `#.#.#` / `.....` / `#.#.#` | 5 |
| 1 | mapa 5×5 cheio de árvores | 30 |
| 2 | mapa 3×3 de árvores espaçadas de 3 em 3 | 6 |
| 2 | mapa 7×7 cheio de árvores | 196 |

## Desafio 1: quadrados alinhados à grade

A ideia é escolher cada árvore como o **canto superior esquerdo** de um possível quadrado e testar lados cada vez maiores. Assim, cada quadrado é contado uma única vez.

```python
with open("input.txt") as arquivo:
    mapa = [linha.strip() for linha in arquivo if linha.strip()]

linhas = len(mapa)
colunas = len(mapa[0])
quadrados = 0

for l in range(linhas):
    for c in range(colunas):
        if mapa[l][c] == "#":
            lado = 1
            while l + lado < linhas and c + lado < colunas:
                if mapa[l][c + lado] == "#" and mapa[l + lado][c] == "#" and mapa[l + lado][c + lado] == "#":
                    quadrados += 1
                lado += 1

print("resposta :", quadrados)
```

**Passo a passo:**

1. Cada linha do `input.txt` vira uma string na lista `mapa`. Guardamos o número de `linhas` e de `colunas`.
2. Os dois `for` visitam cada posição `(l, c)`. Só interessam as posições com árvore, porque é ali que um quadrado pode começar.
3. A partir de cada árvore, testamos `lado = 1, 2, 3...`. O `while` para quando o quadrado sairia do mapa.
4. Para cada lado, conferimos os outros 3 cantos: superior direito `mapa[l][c + lado]`, inferior esquerdo `mapa[l + lado][c]` e inferior direito `mapa[l + lado][c + lado]`. Se os três forem `#`, achamos um quadrado.

## Desafio 2: quadrados girados

Com rotação, não dá mais para pensar em "lado" na horizontal e na vertical. A nova ideia é usar **dois pontos como um lado do quadrado** e descobrir onde ficam os outros dois cantos.

```python
with open("input.txt") as arquivo:
    mapa = [linha.strip() for linha in arquivo if linha.strip()]

arvores = set()
for l in range(len(mapa)):
    for c in range(len(mapa[l])):
        if mapa[l][c] == "#":
            arvores.add((l, c))

contagem = 0
for l1, c1 in arvores:
    for l2, c2 in arvores:
        if (l1, c1) != (l2, c2):
            dl = l2 - l1
            dc = c2 - c1
            if (l2 - dc, c2 + dl) in arvores and (l1 - dc, c1 + dl) in arvores:
                contagem += 1

print("resposta :", contagem // 4)
```

**Passo a passo:**

1. Guardamos a posição de todas as árvores em um conjunto (`set`). Assim, perguntar "existe árvore aqui?" é uma consulta rápida, sem varrer o mapa inteiro.
2. Testamos todos os pares de árvores `(1)` e `(2)`, tratando o segmento entre elas como um lado do quadrado. O vetor desse lado é `(dl, dc)`.
3. Girar um vetor 90° dá `(-dc, dl)`. Somando esse vetor aos dois pontos, obtemos os outros dois cantos do quadrado: `(l2 - dc, c2 + dl)` e `(l1 - dc, c1 + dl)`.
4. Se as duas posições também têm árvore, o par forma um quadrado.
5. Cada quadrado tem 4 lados, e cada lado é encontrado uma vez nesse sentido de giro. Por isso o total é dividido por 4 no final (`contagem // 4`).

Essa mesma conta serve para os quadrados alinhados à grade e para os inclinados, então o Desafio 2 conta todos de uma vez.

## Como rodar

1. Baixe o **seu mapa** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia03`).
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
| `desafio_01.py` | Solução do Desafio 1 (quadrados alinhados à grade) |
| `desafio_02.py` | Solução do Desafio 2 (quadrados em qualquer rotação) |