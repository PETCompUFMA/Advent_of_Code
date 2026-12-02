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