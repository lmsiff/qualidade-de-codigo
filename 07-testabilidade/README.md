# 07 – Testabilidade

## ❌ Problema no código ruim (`ruim.py`)

- `enviar_boas_vindas` instancia `smtplib.SMTP` diretamente — impossível testar sem um servidor real
- `registrar_usuario` chama `enviar_boas_vindas` de forma hard-coded — não há como substituir o comportamento em testes
- Testar o cadastro de usuário **sempre** tentaria enviar um e-mail de verdade

## ✅ Por que o código bom é melhor

- `UserRegistrationService` recebe qualquer objeto que implemente `EmailSender` via **injeção de dependência**
- Em testes, `MockEmailSender` substitui o SMTP real — sem rede, sem credenciais, sem efeitos colaterais
- Os testes são rápidos, determinísticos e isolados
- `bom_test.py` demonstra 4 casos de teste executáveis com `pytest`

## 🔧 O que foi aplicado para melhorar

- **Injeção de dependência**: o serviço recebe o `EmailSender` pelo construtor
- **Protocol (interface estrutural)**: qualquer objeto com método `send(to, subject, body)` é aceito
- **Mock object** (`MockEmailSender`): captura chamadas sem efeitos externos
- **pytest fixtures**: reutilização limpa de setup nos testes

### Como executar os testes
```bash
cd 07-testabilidade
pip install pytest
pytest bom_test.py -v
```
