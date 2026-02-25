# 06 – Robustez

## ❌ Problema no código ruim (`ruim.py`)

- Arquivo aberto sem `with`, podendo vazar recursos se ocorrer um erro
- Nenhum tratamento para: arquivo inexistente, formato errado, coluna ausente, valor não numérico
- Qualquer falha causa uma exceção não tratada que derruba o programa
- Não há feedback ao usuário sobre o que deu errado

## ✅ Por que o código bom é melhor

- Valida existência e extensão do arquivo **antes** de abrir
- Usa `with open(...)` garantindo fechamento mesmo em caso de erro
- Captura `ValueError` por linha, registrando o problema e **continuando** o processamento
- Captura `PermissionError` para ambientes restritos
- Verifica se a coluna `"valor"` existe antes de iterar
- Retorna `None` em caso de falha (em vez de lançar exceção) e loga a razão

## 🔧 O que foi aplicado para melhorar

- **Validação de pré-condições** (arquivo existe? extensão correta? coluna presente?)
- **Try/except granular** por linha para não perder todo o processamento por um dado ruim
- **`logging`** em vez de `print` para rastreabilidade em produção
- **`pathlib.Path`** para manipulação robusta e portável de caminhos
- **Context manager** (`with`) para gestão segura de recursos
