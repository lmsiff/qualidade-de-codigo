# 01 – Legibilidade

## ❌ Problema no código ruim (`ruim.py`)

- Nomes de variáveis e funções sem significado: `calc`, `x`, `lst`, `f`, `t`, `i`, `p`, `q`
- Números mágicos espalhados pelo código (`0.05`, `0.10`, `0.20`, `100`, `15`) sem qualquer contexto
- Impossível entender o propósito sem ler cada linha detalhadamente
- Parâmetro `f` representa uma "categoria de desconto", mas nada indica isso

## ✅ Por que o código bom é melhor

- Nomes descritivos revelam a intenção: `calculate_order_total`, `customer_total_purchases`, `discount_category`
- Constantes nomeadas (`DISCOUNT_RATES`, `LOYALTY_DISCOUNT_THRESHOLD`) eliminam números mágicos
- Cada função tem uma única responsabilidade clara
- O código pode ser lido quase como linguagem natural

## 🔧 O que foi aplicado para melhorar

- **Nomes significativos** para variáveis, parâmetros e funções
- **Constantes** para valores fixos com semântica clara
- **Decomposição em funções** pequenas e focadas
- **Guard block** `if __name__ == "__main__"` para separar lógica de execução
