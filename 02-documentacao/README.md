# 02 – Documentação

## ❌ Problema no código ruim (`ruim.py`)

- Nenhum comentário, docstring ou module docstring
- Os tipos de entrada e saída não estão especificados
- A string `"cf"` significa "celsius para fahrenheit"? Não há como saber sem ler o código todo
- Sem exemplos de uso

## ✅ Por que o código bom é melhor

- **Module docstring** explica o propósito do módulo logo no início
- Cada função tem uma **docstring completa** com: descrição, fórmula, `Args`, `Returns` e `Example`
- **Type hints** (`float -> float`) tornam as assinaturas autoexplicativas
- Constante `KELVIN_OFFSET` comentada com justificativa física
- Exemplos concretos nos docstrings permitem uso imediato e facilitam testes com `doctest`

## 🔧 O que foi aplicado para melhorar

- **Docstrings** no padrão Google/NumPy
- **Type annotations** (PEP 484)
- **Constante nomeada** com comentário explicativo
- **Funções separadas** por direção de conversão (eliminando o `if/elif` ilegível)
- **Module-level docstring** descrevendo o escopo do módulo
