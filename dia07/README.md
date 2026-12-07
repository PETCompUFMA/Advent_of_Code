# Dia 7: Fluxos de Lava

Resolução em **Python** dos dois desafios do Dia 7. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

O desafio apresenta um conjunto de pontos que possuem coordenadas em um plano. O problema fornece informações sobre a posição desses pontos por meio de três tipos de relações:

- Um ponto está em uma coordenada específica.
- Um ponto está a determinado deslocamento de outro ponto.
- Um ponto está exatamente no meio de outros dois pontos.

Cada linha do input representa uma dessas relações.

Por exemplo:

```text
A is at 10,20
B is 5,3 from A
C is between A and B
```

Isso significa que:

- O ponto `A` está na coordenada `(10,20)`.
- O ponto `B` está 5 unidades à direita e 3 acima de `A`.
- O ponto `C` está exatamente no meio do caminho entre `A` e `B`.

| Desafio | Pedido |
|---|---|
| **1** | Descobrir as coordenadas do ponto `SHOVEL`. |
| **2** | Descobrir as coordenadas do ponto `X`. |

## Como interpretar as relações

A resolução começa lendo todas as linhas do input e identificando qual tipo de relação cada uma representa.

```python
with open("input.txt") as arquivo:
    linhas = [linha.split() for linha in arquivo if linha.strip()]

equacoes = []
nomes = set()

for p in linhas:
    a = p[0]
    nomes.add(a)

    if p[2] == "at":
        x, y = map(int, p[3].split(","))
        equacoes.append(({a: 1}, x, y))

    elif p[2] == "between":
        b, c = p[3], p[5]
        nomes.update((b, c))

        d = {a: 2}
        d[b] = d.get(b, 0) - 1
        d[c] = d.get(c, 0) - 1

        equacoes.append((d, 0, 0))

    else:
        dx, dy = map(int, p[2].split(","))
        b = p[4]
        nomes.add(b)

        equacoes.append(({a: 1, b: -1}, dx, dy))
```

Cada relação é transformada em uma equação matemática.

### 1. Coordenada fixa

Quando o enunciado informa que um ponto está em uma coordenada específica:

```text
A is at 10,20
```

Temos:

\[
A_x = 10
\]

\[
A_y = 20
\]

Esses valores são conhecidos diretamente.

### 2. Deslocamento entre pontos

Quando um ponto está a determinado deslocamento de outro:

```text
B is 5,3 from A
```

As coordenadas de `B` são obtidas somando os deslocamentos às coordenadas de `A`:

\[
B_x-A_x=5
\]

\[
B_y-A_y=3
\]

O deslocamento pode ser positivo ou negativo, dependendo da direção.

### 3. Ponto intermediário

Quando um ponto está exatamente entre outros dois:

```text
C is between A and B
```

Isso significa que `C` é o ponto médio entre `A` e `B`.

A fórmula do ponto médio é:

\[
C_x=\frac{A_x+B_x}{2}
\]

\[
C_y=\frac{A_y+B_y}{2}
\]

Reorganizando as equações:

\[
2C_x-A_x-B_x=0
\]

\[
2C_y-A_y-B_y=0
\]

Dessa forma, todas as relações podem ser representadas como equações lineares.

## Desafio 1: encontrar o ponto SHOVEL

O primeiro desafio pede as coordenadas do ponto `SHOVEL`.

Uma abordagem inicial seria tentar descobrir as coordenadas de cada ponto individualmente, usando as relações já conhecidas. Entretanto, o input possui muitas relações interligadas, incluindo dependências circulares e mais de uma relação envolvendo o mesmo ponto.

Por isso, não podemos simplesmente guardar uma única regra por ponto ou depender de uma sequência específica de cálculos.

A solução transforma **todas as relações em um sistema de equações lineares**.

### Como resolver o sistema

Utilizamos o método de **eliminação de Gauss**, que permite resolver sistemas de equações por meio de operações entre linhas.

O processo é realizado separadamente para as coordenadas X e Y.

Primeiro, cada ponto recebe um índice numérico:

```python
ordem = sorted(nomes)
indice = {nome: i for i, nome in enumerate(ordem)}
n = len(ordem)
```

Isso permite representar os pontos por posições dentro das estruturas utilizadas pelo algoritmo.

Em seguida, montamos as equações para um dos eixos:

```python
def resolver(eixo):
    R = []
    B = []

    for d, x, y in equacoes:
        R.append({indice[k]: float(v) for k, v in d.items() if v})
        B.append(float(x if eixo == 0 else y))
```

- `R` armazena os coeficientes das equações.
- `B` armazena os valores do lado direito.
- `eixo == 0` representa X.
- `eixo == 1` representa Y.

As equações são armazenadas utilizando dicionários para guardar apenas os coeficientes diferentes de zero. Isso evita trabalhar com matrizes enormes cheias de valores desnecessários.

### Eliminação de Gauss

O algoritmo procura uma variável que possa ser utilizada como pivô e realiza operações para eliminar essa variável das outras equações.

```python
    ativas = set(range(len(R)))
    colunas = [set() for _ in range(n)]

    for i, linha in enumerate(R):
        for j in linha:
            colunas[j].add(i)

    pivots = []

    while True:
        melhor = None

        for j in range(n):
            candidatas = colunas[j] & ativas

            if candidatas and (melhor is None or len(candidatas) < melhor[0]):
                melhor = (len(candidatas), j, candidatas)

        if melhor is None:
            break

        _, j, candidatas = melhor
        i = min(candidatas, key=lambda k: len(R[k]))
        pivo = R[i][j]

        for k in R[i]:
            R[i][k] /= pivo

        B[i] /= pivo
```

A escolha do pivô procura reduzir a quantidade de operações e evitar que as equações fiquem desnecessariamente grandes.

Depois, eliminamos a variável escolhida das demais equações:

```python
        for h in list(candidatas):
            if h == i:
                continue

            fator = R[h].get(j, 0)

            if fator:
                for k, v in R[i].items():
                    novo = R[h].get(k, 0) - fator * v

                    if abs(novo) < 1e-9:
                        if k in R[h]:
                            del R[h][k]
                            colunas[k].discard(h)
                    else:
                        if k not in R[h]:
                            colunas[k].add(h)

                        R[h][k] = novo

                B[h] -= fator * B[i]

        ativas.remove(i)
        pivots.append((j, i))
```

O valor `1e-9` é utilizado como tolerância numérica para tratar valores muito próximos de zero, já que os cálculos utilizam números de ponto flutuante.

Por fim, recuperamos os valores das variáveis:

```python
    valores = [0.0] * n

    for j, i in reversed(pivots):
        valores[j] = B[i] - sum(
            v * valores[k]
            for k, v in R[i].items()
            if k != j
        )

    return valores
```

Como as equações foram organizadas em formato triangular durante a eliminação, podemos recuperar os valores começando pelos últimos pivôs.

Depois disso, basta executar a resolução para os dois eixos e consultar o ponto desejado:

```python
x = resolver(0)
y = resolver(1)

alvo = indice["SHOVEL"]

print("Resposta:", round(x[alvo]), ",", round(y[alvo]), sep="")
```

## Desafio 2: encontrar o ponto X

O segundo desafio utiliza o mesmo sistema de equações do primeiro.

A diferença está apenas no ponto que precisamos consultar.

Como já calculamos as coordenadas de todos os pontos, não precisamos construir outro algoritmo ou repetir todo o processo de interpretação do input.

Basta substituir:

```python
alvo = indice["SHOVEL"]
```

Por:

```python
alvo = indice["X"]
```

Assim, o mesmo sistema resolve os dois desafios.

## Como rodar

1. Baixe o **seu input** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia07`). O mesmo arquivo serve para os dois desafios.
3. Abra o terminal nesta pasta e rode:

```bash
python desafio_01.py
python desafio_02.py
```

4. Copie as coordenadas que aparecerem no terminal e envie no site. O formato da resposta é `x,y`, sem espaços.

## Observações

- Cada participante recebe um **input diferente**, então as coordenadas finais podem variar. O que vale para todos é a lógica da solução.
- Todas as relações precisam ser preservadas, inclusive quando um mesmo ponto aparece em várias linhas.
- O sistema é resolvido separadamente para X e Y, pois as duas coordenadas possuem equações independentes.
- A solução utiliza eliminação de Gauss com matrizes esparsas, armazenando somente os coeficientes necessários.
- O `input.txt` não é publicado neste repositório, conforme o pedido do Advent of Code.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `desafio_01.py` | Solução do Desafio 1 (coordenadas do ponto SHOVEL) |
| `desafio_02.py` | Solução do Desafio 2 (coordenadas do ponto X) |
