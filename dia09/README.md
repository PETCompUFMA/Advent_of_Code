# Dia 9: Salão Pacífico

Resolução em **Python** dos dois desafios do Dia 9. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

O seu input é o esboço do lado danificado de uma placa-mãe, em forma de grade. Cada posição tem uma destas peças:

| Peça | Significado |
|---|---|
| `#` | Obstáculo: nenhuma trilha passa por ali |
| `.` | Trilha danificada: sabemos que devia haver uma trilha, mas não o formato |
| `\|` | Trilha vertical (liga acima e abaixo) |
| `-` | Trilha horizontal (liga à esquerda e à direita) |
| `F` | Canto que liga abaixo e à direita |
| `7` | Canto que liga abaixo e à esquerda |
| `L` | Canto que liga acima e à direita |
| `J` | Canto que liga acima e à esquerda |

Nesta placa, **toda trilha liga em exatamente 2 direções**. Cada formato tem um tempo base de impressão: `|`=2, `-`=3, `F`=5, `7`=7, `L`=11 e `J`=13. O tempo real é o tempo base multiplicado pelo **fator de posição**: `1 + linha + 1000 × coluna` (a linha e a coluna começam em 0).

| Desafio | Pedido |
|---|---|
| **1** | Deduzir o formato de **todas as trilhas danificadas que for possível** e somar o tempo de impressão das trilhas conhecidas e deduzidas |
| **2** | Deduzir o formato de **todas** as trilhas, de modo que o tabuleiro inteiro seja **um único laço fechado**, e somar o tempo de impressão |

**Exemplos do enunciado:**

| Desafio | Tabuleiro | Tempo |
|---|---|---|
| 1 | `F-7` / `\|#\|` / `L-J` | 50104 |
| 1 | tabuleiro de 6×6 do enunciado | 290521 |
| 1 | tabuleiro de 10×10 do enunciado | 1853455 |
| 2 | o mesmo de 6×6, reparado como um laço único | 662985 |
| 2 | o mesmo de 10×10, reparado como um laço único | 2663193 |

## Ideia principal: candidatos e eliminação

As duas soluções partem da mesma ideia, parecida com um sudoku. Cada posição guarda o conjunto de formas que ainda são **possíveis**, e vamos eliminando as impossíveis:

- Uma posição com `.` começa com as 6 formas possíveis.
- Um `#` fica sem nenhuma forma.
- Uma trilha já conhecida fica só com a sua própria forma.

Uma forma é **válida** em uma posição se, olhando as 4 direções:

- **Direção em que a forma liga:** a vizinha precisa existir e ter alguma forma que ligue de volta. Um `#` ou a borda do tabuleiro eliminam a forma.
- **Direção em que a forma não liga:** a vizinha não pode ser obrigada a ligar para esta posição. Uma trilha conhecida apontando para cá, por exemplo, elimina as formas que não ligam nela.

## Desafio 1: deduzir o que dá

```python
pendentes = [pos for pos, opcoes in candidatos.items() if len(opcoes) > 1]

while pendentes:
    l, c = pendentes.pop()
    atuais = candidatos[(l, c)]
    novos = {f for f in atuais if valida(l, c, f)}
    if novos != atuais:
        candidatos[(l, c)] = novos
        for dl, dc in direcoes.values():
            vizinha = (l + dl, c + dc)
            if vizinha in candidatos and len(candidatos[vizinha]) > 1:
                pendentes.append(vizinha)
```

**Passo a passo:**

1. `pendentes` guarda as posições a revisar, no começo todas as danificadas.
2. Para cada posição, mantemos só as formas que a função `valida` aceita.
3. Se alguma forma foi eliminada, as vizinhas voltam para a lista, porque a mudança pode eliminar opções nelas também.
4. Quando a lista esvazia, não há mais nada a deduzir.
5. Somamos o tempo de todas as posições que ficaram com **uma única forma**, conhecidas ou deduzidas. Obstáculos e trilhas ainda indefinidas não contam.

## Desafio 2: um único laço fechado

Agora pensamos nas **ligações entre trilhas vizinhas**: cada uma pode estar em uso (`1`), descartada (`-1`) ou indefinida (`0`). O objetivo é que todas as trilhas formem **um laço só**.

**Passo a passo:**

1. **Regras de cada trilha.** Se uma posição já tem 2 ligações em uso, as outras são descartadas. Se só restam exatamente 2 possíveis, as duas entram em uso. Se restam menos de 2, há uma contradição.
2. **Evitar laços pequenos.** O código guarda, para cada pedaço de caminho, as duas pontas e o tamanho. Fechar um laço **menor que o tabuleiro** é proibido. Quando uma ligação junta dois pedaços, se as duas pontas do novo pedaço estiverem lado a lado, a ligação entre elas é descartada, porque fecharia um laço pequeno.
3. **Propagar.** Cada decisão pode forçar outras nas vizinhas. Uma fila guarda as posições a rever, e o código repete até não haver mais nada a deduzir.
4. **Buscar.** Se sobrarem ligações indefinidas, o código tenta "usar" e "descartar" cada uma, propaga de novo e volta atrás se encontrar uma contradição (busca com retrocesso, ou *backtracking*).
5. **Somar o tempo.** Com todas as ligações decididas, o formato de cada trilha sai das suas 2 ligações, e a conta é a mesma do Desafio 1.

Os códigos completos estão em `desafio_01.py` e `desafio_02.py`. Nas direções, `c`, `b`, `e` e `d` significam cima, baixo, esquerda e direita.

## Como rodar

1. Baixe o **seu input** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia09`). O mesmo arquivo serve para os dois desafios.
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
| `desafio_01.py` | Solução do Desafio 1 (deduz as trilhas e soma o tempo) |
| `desafio_02.py` | Solução do Desafio 2 (reparo em um único laço fechado) |