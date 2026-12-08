# Dia 8: Palavra de Passe

Resolução em **Python** dos dois desafios do Dia 8. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

Os elfos geram a senha de uma estação a partir de uma **semente** (um texto curto) e de dois parâmetros. O seu input tem três linhas:

```
Seed: abcde
Password start: 60
Password length: 8
```

O texto da semente é **esticado em passos**. No passo `N` (começando em `N = 1`), pegamos as `N` letras que começam na `N`-ésima letra do texto, **invertemos a ordem** delas e colocamos no **fim** do texto. Depois que o texto fica comprido o bastante, a senha são as `Password length` letras que começam na posição `Password start`.

| Desafio | Pedido |
|---|---|
| **1** | Achar a senha com o `Password start` do input |
| **2** | Achar a senha somando **100000000000000** (100 trilhões) ao `Password start` |

**Exemplos do enunciado** (semente `abcde`, início `60`, tamanho `8`):

| Desafio | Início usado | Senha |
|---|---|---|
| 1 | 60 | `dceacbed` |
| 2 | 100000000000060 | `edebcaac` |

## Desafio 1: esticar o texto de verdade

Com o `Password start` pequeno, basta fazer o que o enunciado manda: esticar o texto até ele ficar comprido o bastante e depois ler a senha.

```python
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
```

**Passo a passo:**

1. Lemos a semente, o início e o tamanho. O `split(":")` separa o nome do valor em cada linha.
2. O `texto` começa igual à semente, e `passo` começa em `1`.
3. Enquanto o texto não chegar à última letra da senha (`inicio - 1 + tamanho`), pegamos `passo` letras começando na `passo`-ésima (`texto[passo - 1:passo - 1 + passo]`). Em Python, as posições começam em 0, por isso o `- 1`.
4. `trecho[::-1]` inverte as letras, e `texto += ...` as coloca no fim. Depois passamos ao passo seguinte.
5. Quando o texto já é grande o bastante, `texto[inicio - 1:inicio - 1 + tamanho]` é a senha.

## Desafio 2: uma posição gigante

Somando 100 trilhões ao início, o texto teria 100 trilhões de letras. Isso não cabe na memória de nenhum computador. A saída é **descobrir de onde vem cada letra**, sem montar o texto.

**A ideia:** toda letra adicionada em um passo é uma **cópia de uma letra mais antiga**, em ordem inversa. Então, para saber a letra da posição `P`, seguimos o caminho para trás até cair dentro da semente.

```python
from math import isqrt

with open("input.txt") as arquivo:
    linhas = [linha.strip() for linha in arquivo if linha.strip()]

semente = linhas[0].split(":")[1].strip()
inicio = int(linhas[1].split(":")[1]) + 100000000000000
tamanho = int(linhas[2].split(":")[1])


def letra(posicao):
    while posicao > len(semente):
        faltam = posicao - len(semente)
        passo = (isqrt(8 * faltam + 1) - 1) // 2
        while passo * (passo + 1) // 2 < faltam:
            passo += 1
        antes = len(semente) + passo * (passo - 1) // 2
        indice = posicao - antes
        posicao = 2 * passo - indice
    return semente[posicao - 1]


senha = ""
for posicao in range(inicio, inicio + tamanho):
    senha += letra(posicao)

print("resposta :", senha)
```

**Passo a passo:**

1. **Em que passo a letra nasceu.** Depois do passo `N`, o texto tem `len(semente) + N(N+1)/2` letras. Com isso, achamos o passo `N` em que a posição foi adicionada: o menor `N` que faz esse total chegar à posição. O `isqrt` (raiz quadrada inteira) dá uma boa estimativa, e o pequeno `while` ajusta.
2. **De onde ela foi copiada.** No passo `N`, as letras copiadas são as `N` que começam na posição `N`, e entram ao contrário. Se a posição é a `indice`-ésima letra do bloco novo, ela veio da posição `2N - indice`.
3. **Repetir.** A nova posição é bem menor que a anterior (algo como a raiz quadrada dela). Repetimos até a posição cair dentro da semente, e aí lemos a letra direto. Para posições na casa de 100 trilhões, bastam cerca de 5 repetições.
4. **Montar a senha.** Chamamos `letra(posicao)` para cada posição da senha e juntamos o resultado.

## Como rodar

1. Baixe o **seu input** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia08`), com as três linhas (`Seed`, `Password start` e `Password length`). O mesmo arquivo serve para os dois desafios.
3. Abra o terminal nesta pasta e rode:

```
python desafio_01.py
python desafio_02.py
```

4. Copie o texto que aparecer em `resposta :` e envie no site.

## Observações

- Cada conta recebe um **input diferente**, então a senha final é diferente para cada pessoa. O que vale para todos é o código.
- O `input.txt` não é publicado neste repositório, conforme o pedido do Advent of Code.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `desafio_01.py` | Solução do Desafio 1 (estica o texto e lê a senha) |
| `desafio_02.py` | Solução do Desafio 2 (acha cada letra sem montar o texto) |