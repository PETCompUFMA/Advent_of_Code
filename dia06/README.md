# Dia 6: Campo de Pouso Obscuro

Resolução em **Python** dos dois desafios do Dia 6. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

O sistema de luzes de um aeroporto é uma **grade quadrada**: cada luz se liga às vizinhas de cima, de baixo, da esquerda e da direita (sem diagonais). Os fios estão emaranhados, e o seu input é o **manual de instalação**, com uma linha por luz:

```
5-7,6,2
```

Essa linha significa que a luz `5` se liga às luzes `7`, `6` e `2`. As ligações valem nos dois sentidos: `1-2` é o mesmo que `2-1`.

| Desafio | Pedido |
|---|---|
| **1** | Descobrir o ID da luz que fica **exatamente no meio** da grade |
| **2** | Orientar a grade colocando as luzes `1`, `2` e `3` em coordenadas dadas e descobrir as **coordenadas da luz `2026`** |

**Exemplo do enunciado:** as ligações do manual formam esta grade, e a luz do meio é a `6`:

```
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
```

Se, no exemplo, a luz `1` fosse para `11,20`, a luz `2` para `10,22` e a luz `3` para `12,20`, a luz `7` ficaria em `12,22`.

## Como montar as ligações

As duas soluções começam do mesmo jeito. Cada linha é cortada no `-`, e a parte da direita nas vírgulas. Como as ligações valem nos dois sentidos, cada par é guardado nas duas luzes, em um dicionário de conjuntos (`set`):

```python
vizinhos = {}
for linha in linhas:
    luz, ligadas = linha.split("-")
    for outra in ligadas.split(","):
        vizinhos.setdefault(luz, set()).add(outra)
        vizinhos.setdefault(outra, set()).add(luz)
```

Também usamos a função `distancias`, que faz uma **busca em largura (BFS)** a partir de uma luz e conta quantos fios a separam de cada uma das outras:

```python
def distancias(origem):
    dist = {origem: 0}
    fila = [origem]
    for atual in fila:
        for vizinha in vizinhos[atual]:
            if vizinha not in dist:
                dist[vizinha] = dist[atual] + 1
                fila.append(vizinha)
    return dist
```

## Desafio 1: a luz do meio

Numa grade, só os **4 cantos** têm exatamente 2 vizinhas. As luzes das bordas têm 3 e as do interior têm 4. O centro é a luz que fica **mais perto de todos os cantos ao mesmo tempo**.

```python
cantos = [luz for luz in vizinhos if len(vizinhos[luz]) == 2]
todas = [distancias(canto) for canto in cantos]

centro = None
menor = None
for luz in vizinhos:
    pior = max(dist[luz] for dist in todas)
    if menor is None or pior < menor:
        menor = pior
        centro = luz

print("resposta :", centro)
```

**Passo a passo:**

1. Achamos os 4 cantos (as luzes com 2 vizinhas).
2. Medimos, com a BFS, a distância de cada luz até cada um dos 4 cantos.
3. Para cada luz, olhamos a **maior** dessas 4 distâncias (o pior caso).
4. O centro é a luz em que esse pior caso é o **menor**.

O código supõe que o lado da grade é **ímpar**, como no exemplo, porque só assim existe uma luz exatamente no meio.

## Desafio 2: as coordenadas da luz 2026

Agora precisamos dar coordenadas a cada luz. O problema tem duas partes: descobrir a posição de cada luz **na grade** e depois **girar e espelhar** a grade até as luzes `1`, `2` e `3` caírem nos lugares pedidos.

**Parte 1: posição na grade.** Pegamos um canto `A` e um canto vizinho `B` (um que esteja a `lado - 1` fios de `A`). Numa grade, a distância até `A` é `linha + coluna`, e a distância até `B` é `linha + (lado - 1 - coluna)`. Resolvendo as duas contas, saem a linha e a coluna de cada luz:

```python
local = {}
for luz in vizinhos:
    linha = (dist_a[luz] + dist_b[luz] - (lado - 1)) // 2
    coluna = (dist_a[luz] - dist_b[luz] + (lado - 1)) // 2
    local[luz] = (linha, coluna)
```

Essas posições estão certas a menos de rotação e espelhamento.

**Parte 2: achar a orientação.** Uma grade quadrada pode ser colocada de **8 jeitos**: com ou sem trocar os eixos, e com cada eixo normal ou invertido. Para cada jeito, deslocamos a grade até a luz `1` cair na coordenada pedida e conferimos se as luzes `2` e `3` também caem nos lugares certos. No jeito que encaixa as três, calculamos a posição da luz `2026`.

```python
resposta = None
for trocar in (False, True):
    for sinal_x in (1, -1):
        for sinal_y in (1, -1):
            x1, y1 = posicao("1", trocar, sinal_x, sinal_y)
            desloc_x = ancoras["1"][0] - x1
            desloc_y = ancoras["1"][1] - y1
            confere = True
            for luz in ancoras:
                x, y = posicao(luz, trocar, sinal_x, sinal_y)
                if (x + desloc_x, y + desloc_y) != ancoras[luz]:
                    confere = False
            if confere and resposta is None:
                x, y = posicao(alvo, trocar, sinal_x, sinal_y)
                resposta = (x + desloc_x, y + desloc_y)
```

O código completo, com a função `posicao` e os valores das luzes `1`, `2` e `3`, está em `desafio_02.py`. Para testar com o exemplo do enunciado, basta trocar `ancoras` por `{"1": (11, 20), "2": (10, 22), "3": (12, 20)}` e `alvo` por `"7"`. O resultado deve ser `12,22`.

## Como rodar

1. Baixe o **seu input** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia06`). O mesmo arquivo serve para os dois desafios.
3. Abra o terminal nesta pasta e rode:

```
python desafio_01.py
python desafio_02.py
```

4. Copie o resultado que aparecer em `resposta :` e envie no site. No Desafio 2, o formato é `x,y`, sem espaços.

## Observações

- Cada conta recebe um **input diferente**, então a resposta final é diferente para cada pessoa. O que vale para todos é o código.
- O `input.txt` não é publicado neste repositório, conforme o pedido do Advent of Code.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `desafio_01.py` | Solução do Desafio 1 (ID da luz do meio da grade) |
| `desafio_02.py` | Solução do Desafio 2 (coordenadas da luz 2026 depois de orientar a grade) |