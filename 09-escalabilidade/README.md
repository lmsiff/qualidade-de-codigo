# 09 – Escalabilidade

## ❌ Problema no código ruim (`ruim.py`)

- Dados armazenados em **lista global em memória**: perdidos ao reiniciar o processo
- Busca por nome percorre toda a lista — **O(n)** em cada consulta
- Com milhões de produtos, o processo esgota a memória RAM
- Impossível compartilhar os dados entre múltiplas instâncias do serviço
- Não há como filtrar, ordenar ou paginar sem carregar tudo em memória

## ✅ Por que o código bom é melhor

- **SQLite** persiste os dados em disco — sobrevive a reinicializações
- **Índice** na coluna `name` reduz buscas para **O(log n)**
- Banco de dados pode ser substituído por PostgreSQL/MySQL apenas trocando a string de conexão
- `ProductRepository` encapsula o acesso a dados — a lógica de negócio não sabe *como* os dados são armazenados

## 🔧 O que foi aplicado para melhorar

- **SQLite + índice** para consultas eficientes e persistentes
- **Padrão Repository**: separa acesso a dados da lógica de negócio
- **`@dataclass`**: modelo de dados limpo e imutável
- **Prepared statements** (placeholders `?`): previnem SQL Injection (bônus de segurança)
- Arquitetura facilmente migrável para bancos mais robustos (PostgreSQL, MySQL)
