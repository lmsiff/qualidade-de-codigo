def notificar(usuario, mensagem, tipo):
    if tipo == "email":
        print(f"[EMAIL] Para: {usuario['email']} | Msg: {mensagem}")
        if usuario.get("premium"):
            print(f"[EMAIL-PREMIUM] Template especial para {usuario['email']}")
    elif tipo == "sms":
        print(f"[SMS] Para: {usuario['telefone']} | Msg: {mensagem}")
        if usuario.get("premium"):
            print(f"[SMS-PREMIUM] SMS especial para {usuario['telefone']}")
    elif tipo == "push":
        print(f"[PUSH] Para: {usuario['device_id']} | Msg: {mensagem}")
        if usuario.get("premium"):
            print(f"[PUSH-PREMIUM] Notificação especial para {usuario['device_id']}")
    else:
        print("Tipo desconhecido")


usuario = {"email": "a@b.com", "telefone": "11999", "device_id": "abc", "premium": True}
notificar(usuario, "Olá!", "email")
notificar(usuario, "Olá!", "sms")
