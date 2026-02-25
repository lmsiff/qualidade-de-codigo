# 05 – Manutenibilidade

## ❌ Problema no código ruim (`ruim.py`)

- Uma única função gigante com múltiplos `if/elif` trata todos os canais
- Adicionar um novo canal (ex: WhatsApp) exige **modificar** a função existente, arriscando quebrar os outros canais
- Lógica de usuário premium duplicada dentro de cada branch
- Alto acoplamento: a função conhece todos os detalhes de todos os canais

## ✅ Por que o código bom é melhor

- Cada canal é uma **classe isolada** — adicionar WhatsApp significa criar `WhatsAppChannel` e registrá-lo, sem tocar em nada existente
- Segue o **Princípio Aberto/Fechado (OCP)** do SOLID: aberto para extensão, fechado para modificação
- `NotificationService` desconhece os detalhes de cada canal — apenas delega

## 🔧 O que foi aplicado para melhorar

- **Classe abstrata** (`ABC`) define o contrato de todos os canais
- **Polimorfismo**: `send()` e `send_premium()` são sobrescritos por cada implementação
- **Registro dinâmico** (`register`) permite adicionar canais sem alterar o serviço
- **Princípios SOLID**: SRP (cada classe tem uma responsabilidade) e OCP aplicados
