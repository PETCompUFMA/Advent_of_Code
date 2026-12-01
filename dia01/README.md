# Dia 1: Galpão empoeirado

Resolução em **Python** dos dois desafios do Dia 1. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

Você recebe uma lista de IDs (um por linha), que é o seu input do desafio.

| Desafio | Pedido |
|---|---|
| **1** | Achar os **3 IDs mais comuns** da lista e multiplicar os três |
| **2** | Achar os **3 IDs menos comuns** da lista e multiplicar os três |

**Exemplo** (usado no enunciado): na lista `57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76`:

| ID | 57 | 43 | 76 | 78 | 45 | 55 |
|---|---|---|---|---|---|---|
| Vezes que aparece | 6 | 5 | 4 | 3 | 2 | 1 |

- Desafio 1: mais comuns são `57`, `43` e `76`, e 57 × 43 × 76 = **186276**
- Desafio 2: menos comuns são `55`, `45` e `78`, e 55 × 45 × 78 = **193050**

## Como a solução funciona

Os dois desafios usam a mesma ideia: **contar quantas vezes cada ID aparece**, **ordenar pela contagem** e **pegar os 3 primeiros**. A única diferença é o sentido da ordenação.

### Passo 1: ler os IDs

```python
with open("input.txt") as arquivo:
    ids = [linha.strip() for linha in arquivo if linha.strip()]
```

Lê o `input.txt` linha por linha. O `strip()` tira espaços e quebras de linha, e o `if linha.strip()` ignora linhas vazias. O resultado é uma lista com todos os IDs.

### Passo 2: contar com um dicionário

```python
contagem = {}
for id_ in ids:
    if id_ in contagem:
        contagem[id_] += 1
    else:
        contagem[id_] = 1
```

O dicionário `contagem` guarda cada ID e quantas vezes ele apareceu. Se o ID já está no dicionário, somamos 1. Se não está, criamos a entrada com valor 1.

### Passo 3: ordenar pela quantidade

Desafio 1 (do maior para o menor):

```python
ordenados = sorted(contagem.items(), key=lambda par: par[1], reverse=True)
```

Desafio 2 (do menor para o maior):

```python
ordenados = sorted(contagem.items(), key=lambda par: par[1])
```

`contagem.items()` devolve os pares `(id, quantidade)`. O `key=lambda par: par[1]` diz que o critério de ordenação é a quantidade (posição 1 do par). Com `reverse=True`, o mais frequente vem primeiro. Sem ele, o menos frequente vem primeiro.

### Passo 4: pegar os 3 primeiros e multiplicar

```python
tres = ordenados[:3]
resultado = 1
for id_, quantidade in tres:
    resultado *= int(id_)
```

`ordenados[:3]` pega os três primeiros da lista já ordenada. O resultado começa em `1`, porque 1 não altera uma multiplicação, e cada ID é convertido para número com `int()` e multiplicado.

## Como rodar

1. Faça login no [site oficial](https://adventofcode.com) e baixe o **seu input** do desafio ("get your puzzle input").
2. Salve o arquivo como `input.txt` **dentro desta pasta** (`dia01`).
3. Abra o terminal nesta pasta e rode:

```
python desafio_01.py
python desafio_02.py
```

4. Copie o número impresso em `Resposta` e cole na caixa **Answer** do site. O Desafio 2 só é liberado depois que a resposta do Desafio 1 for aceita.

Se aparecer `FileNotFoundError`, o terminal está em outra pasta ou o arquivo não se chama `input.txt`.

## Observações

- Cada conta recebe um **input diferente**, então a resposta final é diferente para cada pessoa. O que vale para todos é o código.
- O `input.txt` não é publicado neste repositório, conforme o pedido do Advent of Code.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `desafio_01.py` | Solução do Desafio 1 (3 IDs mais comuns) |
| `desafio_02.py` | Solução do Desafio 2 (3 IDs menos comuns) |