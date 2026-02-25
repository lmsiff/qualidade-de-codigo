# 03 – Padronização

## ❌ Problema no código ruim (`ruim.py`)

- Imports múltiplos na mesma linha (`import json,os`) — viola PEP 8
- Funções com nomes em `PascalCase` (`CadastrarUsuario`) — Python usa `snake_case` para funções
- Indentação inconsistente (mistura de 1 e 4 espaços)
- Espaços irregulares em chamadas de função e assinaturas
- Comparação `u != None` em vez de `u is not None`
- Variáveis nomeadas em maiúsculas sem serem constantes (`DATA`)
- Ausência de `encoding` no `open()`, podendo causar problemas multiplataforma

## ✅ Por que o código bom é melhor

- Segue integralmente a **PEP 8** (guia oficial de estilo Python)
- `snake_case` para funções e variáveis, `UPPER_CASE` apenas para constantes reais
- Indentação uniforme com 4 espaços
- `encoding="utf-8"` explícito em todas as operações de arquivo
- Uso correto de `is not None`

## 🔧 O que foi aplicado para melhorar

- **PEP 8**: imports separados, nomenclatura correta, espaçamento consistente
- **Type hints** para clareza das assinaturas
- **Constante nomeada** (`MINIMUM_AGE`) em vez de número mágico
- **`ensure_ascii=False` e `indent=2`** para JSON legível e compatível com UTF-8
