# 10 – Segurança

## ❌ Problema no código ruim (`ruim.py`)

| Vulnerabilidade | Detalhe |
|----------------|---------|
| **SQL Injection** | Query montada por concatenação de strings — `"' OR '1'='1"` bypassa autenticação |
| **Senha em texto puro** | Qualquer acesso ao banco expõe todas as senhas imediatamente |
| **User Enumeration** | Mensagens distintas para "usuário não existe" e "senha errada" permitem descobrir usuários válidos |
| **Sem limite de tentativas** | Ataques de força bruta podem testar milhões de senhas sem restrição |

## ✅ Por que o código bom é melhor

- **Prepared statements** (`?` como placeholder): o banco trata o valor como dado, nunca como código SQL
- **bcrypt**: hash adaptativo com salt embutido — mesmo que o banco vaze, as senhas não são recuperáveis
- **Mensagem genérica**: "Credenciais inválidas" não revela qual campo está errado
- **Limite de tentativas**: proteção básica contra brute force

## 🔧 O que foi aplicado para melhorar

- **Prepared statements** para todas as queries (previne SQL Injection)
- **bcrypt** com `gensalt()` automático (previne rainbow tables e força bruta offline)
- **Mensagens de erro genéricas** (previne user enumeration)
- **Contador de tentativas** (proteção contra brute force)
- **Validação de entrada** (usuário e senha não podem ser vazios)

### Instalação da dependência
```bash
pip install bcrypt
```
