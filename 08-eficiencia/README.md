# 08 – Eficiência

## ❌ Problema no código ruim (`ruim.py`)

- Algoritmo com **complexidade O(n²)**: para cada elemento, percorre todos os seguintes
- Verificação `lista[i] not in duplicatas` acrescenta mais uma passagem linear a cada iteração
- Com 50.000 elementos, pode levar dezenas de segundos
- Uso desnecessário de `range(len(...))` em vez de iteração direta

## ✅ Por que o código bom é melhor

- `collections.Counter` faz **uma única passagem** pela lista — complexidade **O(n)**
- Estrutura de hash interna do `Counter` garante contagem em tempo constante por elemento
- Com 50.000 elementos, a execução é praticamente instantânea
- Código mais curto, legível e idiomático em Python

## 🔧 O que foi aplicado para melhorar

- **`collections.Counter`**: conta ocorrências em O(n)
- **List comprehension** para filtrar duplicatas de forma eficiente e legível
- Eliminação do loop aninhado (O(n²) → O(n))

## 📊 Comparação de Desempenho (aproximado, 50.500 elementos)

| Versão | Complexidade | Tempo estimado |
|--------|-------------|----------------|
| `ruim.py` | O(n²) | ~30–120 segundos |
| `bom.py`  | O(n)  | < 0.05 segundos  |
