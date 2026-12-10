# Dia 10: Extensão Gelada

Resolução em **Python** dos dois desafios do Dia 10. Os enunciados completos estão no [site oficial](https://adventofcode.com).

> 💡 Tente resolver sozinho antes de ler a solução!

## O que cada desafio pede

Num lago congelado, grupos de robôs colhem cristais do tempo. O seu input é o mapa de cada região, e as regiões são separadas por **linhas em branco**. Cada mapa tem:

| Símbolo | Significado |
|---|---|
| `.` | Caminho |
| `#` | Cristal: os robôs nunca pisam nele |
| `@` | Robô (na posição inicial) |
| `S` | Abrigo |

Uma instrução move um robô (ou vários, no Desafio 2) uma casa para cima, baixo, esquerda ou direita. Dois robôs não podem ocupar a mesma casa. Para cada região, queremos o **menor número de instruções** para deixar todos os robôs em abrigos, e a resposta final é o **produto** dos valores de todas as regiões.

| Desafio | Pedido |
|---|---|
| **1** | Mover **um robô por vez**: cada instrução vai para um único robô |
| **2** | **Modo broadcast**: cada instrução vai para **todos** os robôs do grupo, e quem não consegue se mover fica parado. Robôs em abrigos também obedecem e podem sair deles |

**Exemplos do enunciado:**

| Desafio | Região | Instruções |
|---|---|---|
| 1 | 1ª, 2ª e 3ª regiões | 28, 36 e 48 (produto 48384) |
| 2 | 1ª, 2ª e 3ª regiões | 21, 16 e 34 (produto 11424) |

## Desafio 1: um robô por vez

Como cada instrução move um só robô, o custo total é a **soma** das distâncias de cada robô até o abrigo escolhido para ele. O desafio é escolher **um abrigo diferente para cada robô** com a menor soma possível.

**Passo 1: distância de cada robô até cada abrigo.** A função `distancias` faz uma busca em largura (BFS) a partir de um robô: anda uma casa por vez nos 4 sentidos, sem passar por `#`, e anota quantas instruções são necessárias para chegar a cada casa. Isso gera a tabela `custos`, com uma linha por robô e uma coluna por abrigo.

```python
custos = []
for robo in robos:
    dist = distancias(mapa, robo)
    custos.append([dist.get(abrigo, INFINITO // 1000) for abrigo in abrigos])
```

**Passo 2: escolher um abrigo para cada robô.** O melhor jeito não é cada robô ir ao abrigo mais perto, porque dois deles podem querer o mesmo. Esse é o clássico problema da **atribuição**, e a função `menor_custo` o resolve com o **algoritmo húngaro**, que também funciona quando há mais abrigos que robôs. Um abrigo inalcançável recebe um custo enorme e nunca é escolhido.

**Passo 3: multiplicar.** O custo mínimo de cada região entra no `produto`.

Como cada robô se move sozinho, a regra de colisão não muda o mínimo: testamos o método contra uma busca exata que respeita as colisões, em quase 2 mil mapas pequenos aleatórios, e os resultados foram idênticos.

## Desafio 2: modo broadcast

**A ideia principal:** no input, cada robô fica numa área **separada** das outras por cristais, e cada área tem exatamente **1 robô e 1 abrigo**. Então os robôs nunca colidem, e o problema vira: achar a **menor sequência de instruções que serve para todos ao mesmo tempo**.

**Passo 1: separar as áreas.** A função `achar_robos` agrupa as casas livres em áreas conectadas. Para cada área, guarda a tabela de movimentos: para cada casa e cada direção, qual é a casa seguinte (ou a mesma casa, se houver cristal).

**Passo 2: por que a busca simples não serve.** Testar todas as sequências, andando todos os robôs juntos, é inviável: com 12 robôs, o número de combinações de posições cresce quase 2 vezes a cada instrução.

**Passo 3: uma estimativa do que falta.** Usamos o algoritmo **A\***, que explora primeiro os caminhos mais promissores. Para saber quais são, calculamos de antemão, para **cada grupo de 3 robôs**, a distância **exata** de qualquer posição até os abrigos (função `distancias_do_grupo`, com uma busca para trás a partir dos abrigos). A estimativa do que falta para uma situação completa é a **maior** dessas distâncias entre os grupos. Ela nunca passa do valor real, e por isso o A\* acha o melhor resultado.

**Passo 4: buscar.** O A\* expande primeiro os estados com menor "passos dados + estimativa". Em regiões com 3 robôs ou menos, o grupo é a região inteira, então a estimativa já é exata.

**Passo 5: multiplicar.** O resultado de cada região entra no `produto`.

Um ponto de atenção: o Desafio 2 supõe que cada área tem **exatamente 1 robô e 1 abrigo**, como no exemplo do enunciado. Se alguma região tivesse dois robôs na mesma área, os robôs poderiam colidir, e esse método não serviria.

Os códigos completos estão em `desafio_01.py` e `desafio_02.py`.

## Como rodar

1. Baixe o **seu input** no site oficial, na página do desafio.
2. Salve como `input.txt` **dentro desta pasta** (`dia10`). O mesmo arquivo serve para os dois desafios.
3. Abra o terminal nesta pasta e rode:

```
python desafio_01.py
python desafio_02.py
```

4. Copie o número que aparecer em `resposta :` e envie no site. O Desafio 2 pode levar algumas dezenas de segundos em mapas grandes.

## Observações

- Cada conta recebe um **input diferente**, então a resposta final é diferente para cada pessoa. O que vale para todos é o código.
- O `input.txt` não é publicado neste repositório, conforme o pedido do Advent of Code.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `desafio_01.py` | Solução do Desafio 1 (um robô por vez, atribuição de menor custo) |
| `desafio_02.py` | Solução do Desafio 2 (modo broadcast, busca A\* por áreas) |