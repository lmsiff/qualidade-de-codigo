# 04 – Reutilização

## ❌ Problema no código ruim (`ruim.py`)

- Lógica de formatação de relatório **duplicada** duas vezes (violação do princípio DRY — *Don't Repeat Yourself*)
- Lógica de conexão SMTP repetida em dois blocos quase idênticos
- Qualquer mudança no formato do relatório ou nas credenciais SMTP exige edição em múltiplos lugares
- Alta chance de bugs por inconsistência entre cópias

## ✅ Por que o código bom é melhor

- `format_report()` é genérica e funciona para qualquer tipo de relatório
- `send_email()` encapsula toda a lógica de envio SMTP — usada uma única vez
- Adicionar um novo tipo de relatório requer apenas criar uma função de alto nível (`send_xyz_report`) e um formatador de linha — sem duplicar infraestrutura

## 🔧 O que foi aplicado para melhorar

- **Princípio DRY**: cada lógica existe em um único lugar
- **Funções de alta ordem**: `format_report` aceita `row_formatter` como parâmetro (Callable), tornando-a genérica
- **Separação de responsabilidades**: formatação, envio e lógica de negócio em funções distintas
- **Context manager** (`with smtplib.SMTP(...)`) para garantir fechamento seguro da conexão
