import time
import random

def encontrar_duplicatas(lista):
    duplicatas = []
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] == lista[j]:
                if lista[i] not in duplicatas:
                    duplicatas.append(lista[i])
    return duplicatas


dados = random.sample(range(1, 50_001), 50_000) + random.sample(range(1, 1_001), 500)
random.shuffle(dados)

inicio = time.perf_counter()
resultado = encontrar_duplicatas(dados)
fim = time.perf_counter()

print(f"Duplicatas encontradas: {len(resultado)}")
print(f"Tempo: {fim - inicio:.4f}s")
