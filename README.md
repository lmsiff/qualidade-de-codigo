# 📦 Exercício – Código de Má Qualidade vs Código de Qualidade

## 👤 Aluno
**Nome:** Lucas Miranda Soares

## 🐍 Linguagem Escolhida
**Python 3.10+**

---

## 💡 O que é Qualidade de Código?

Qualidade de código é a medida em que um código-fonte é **legível, confiável, eficiente e fácil de manter**. Um código de alta qualidade não apenas funciona corretamente hoje, mas também é compreensível para outros desenvolvedores (e para você mesmo no futuro), resistente a falhas e preparado para crescer junto com o sistema.

Os principais pilares da qualidade de código incluem:
- **Legibilidade:** o código comunica sua intenção com clareza
- **Documentação:** comentários e docstrings explicam o *porquê*, não apenas o *o quê*
- **Padronização:** convenções consistentes reduzem a carga cognitiva
- **Reutilização:** módulos bem definidos evitam duplicação
- **Manutenibilidade:** mudanças podem ser feitas com segurança e confiança
- **Robustez:** o sistema se comporta bem mesmo com entradas inesperadas
- **Testabilidade:** o código pode ser verificado de forma automatizada
- **Eficiência:** recursos computacionais são usados de forma adequada
- **Escalabilidade:** a arquitetura suporta crescimento
- **Segurança:** dados e operações são protegidos contra abusos

---

## 📁 Estrutura do Repositório

```
exercicio-qualidade-codigo/
├── 01-legibilidade/
├── 02-documentacao/
├── 03-padronizacao/
├── 04-reutilizacao/
├── 05-manutenibilidade/
├── 06-robustez/
├── 07-testabilidade/
├── 08-eficiencia/
├── 09-escalabilidade/
├── 10-seguranca/
└── README.md
```

Cada pasta contém:
- `ruim.py` — exemplo com problemas de qualidade
- `bom.py` — exemplo com boas práticas aplicadas
- `README.md` — explicação dos problemas e melhorias

---

## ▶️ Como Executar os Exemplos

### Pré-requisitos
```bash
python --version  # Python 3.10+
pip install pytest bcrypt
```

### Executar qualquer exemplo
```bash
# Exemplo de má qualidade
python 01-legibilidade/ruim.py

# Exemplo de boa qualidade
python 01-legibilidade/bom.py
```

### Executar os testes (pasta 07)
```bash
cd 07-testabilidade
pytest bom_test.py -v
```

---

## 🗂️ Resumo dos Exemplos

| Pasta | Critério | Tema do Exemplo |
|-------|----------|-----------------|
| 01 | Legibilidade | Cálculo de desconto em pedidos |
| 02 | Documentação | Conversor de temperatura |
| 03 | Padronização | Cadastro de usuário (PEP 8) |
| 04 | Reutilização | Formatação e envio de relatórios |
| 05 | Manutenibilidade | Sistema de notificações |
| 06 | Robustez | Leitura e processamento de arquivo CSV |
| 07 | Testabilidade | Serviço de envio de e-mail |
| 08 | Eficiência | Busca de duplicatas em lista |
| 09 | Escalabilidade | Armazenamento de produtos |
| 10 | Segurança | Autenticação de usuário |

