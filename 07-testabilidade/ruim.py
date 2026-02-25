import smtplib

def enviar_boas_vindas(email_usuario):
    servidor = smtplib.SMTP("smtp.empresa.com", 587)
    servidor.login("sistema@empresa.com", "senha_super_secreta")
    mensagem = f"Subject: Bem-vindo!\n\nOlá! Sua conta foi criada com sucesso."
    servidor.sendmail("sistema@empresa.com", email_usuario, mensagem)
    servidor.quit()
    print("E-mail enviado!")


def registrar_usuario(nome, email):
    usuario = {"nome": nome, "email": email}
    enviar_boas_vindas(email)
    return usuario


registrar_usuario("Ana", "ana@exemplo.com")
