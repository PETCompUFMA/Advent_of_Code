# Dia 4: Cais Perigoso

Resolução em **Python** dos dois desafios do Dia 4. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

O seu input é uma lista de **códigos de barras** feitos com seis cores: `r` (vermelho), `o` (laranja), `y` (amarelo), `g` (verde), `b` (azul) e `v` (violeta). Em algumas posições a cor não dá para ler, e aparece um `?`.

Uma impressora reproduz o código assim: você dá a ela uma sequência de **instruções** (uma cor por instrução) e ela **repete essa sequência** até completar o tamanho do código. Ela cobra por instrução, então queremos a **menor sequência possível**. Os `?` aceitam qualquer cor.

| Desafio | Pedido |
|---|---|
| **1** | Cada linha do input é um código separado. Somar o número mínimo de instruções de todos |
| **2** | O input, na verdade, é **um código só**: juntando todas as linhas, achar o número mínimo de instruções do código gigante |

**Exemplos do enunciado:**

| Desafio | Código | Instruções mínimas |
|---|---|---|
| 1 | `rgbrgbrgbr` | 3 (`rgb`) |
| 1 | `?rv` | 2 (`vr`) |
| 1 | `o??v???y` | 5 |
| 1 | `??bg?v??` | 4 |
| 1 | `??b?????` | 1 |
| 1 | `???` | 1 |
| 1 | lista inteira do exemplo | 16 (3 + 2 + 5 + 4 + 1 + 1) |
| 2 | exemplo do enunciado, linhas coladas | 16 |

## Ideia principal: posições que se repetem

Se as instruções têm tamanho `T`, a impressora repete a sequência, então:

- as posições `0, T, 2T, ...` do código recebem a **mesma cor**;
- as posições `1, 1+T, 1+2T, ...` recebem outra cor (a segunda instrução);
- e assim por diante, até a posição `T-1`.

Para um tamanho `T` funcionar, cada um desses grupos de posições pode ter **no máximo uma cor diferente** entre as letras legíveis. Os `?` são ignorados, porque aceitam qualquer cor. Se um grupo tiver duas cores diferentes (por exemplo, `r` e `b`), a impressora não consegue produzir as duas com a mesma instrução, e esse `T` não serve.

Testamos `T = 1, 2, 3...` e o primeiro que funcionar é o mínimo. O tamanho do próprio código sempre funciona, então o teste sempre termina.

## Desafio 1: uma linha por código

```python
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
```

**Passo a passo:**

1. Cada linha do `input.txt` vira um código na lista `codigos`. O `total` começa em `0`.
2. Para cada código, testamos `tamanho = 1, 2, 3...`.
3. Para cada `tamanho`, o fatiamento `codigo[inicio::tamanho]` pega um grupo de posições que se repetem. O `set(...) - {"?"}` guarda as cores diferentes que aparecem no grupo, sem contar o `?`.
4. Se algum grupo tiver mais de uma cor, o `tamanho` não serve e passamos ao próximo.
5. Quando todos os grupos servem, achamos o mínimo daquele código, somamos ao `total` e passamos ao próximo código.

## Desafio 2: um código gigante

A lógica é exatamente a mesma, mas agora há **um único código**, formado juntando todas as linhas.

```python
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
```

**Passo a passo:**

1. O `"".join(...)` remove as quebras de linha e cola todas as linhas em um texto só.
2. Testamos `tamanho = 1, 2, 3...` com a mesma conferência dos grupos de posições do Desafio 1.
3. O primeiro `tamanho` em que todos os grupos têm no máximo uma cor é a resposta, e o `break` externo para o teste.

Mesmo com um código muito longo, o programa termina rápido, porque a maioria dos tamanhos é descartada logo nos primeiros grupos.

## Como rodar

1. Baixe o **seu input** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia04`). O mesmo arquivo serve para os dois desafios.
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
| `desafio_01.py` | Solução do Desafio 1 (soma das instruções de cada código) |
| `desafio_02.py` | Solução do Desafio 2 (instruções do código gigante) |