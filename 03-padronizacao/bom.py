import json
import os
from datetime import datetime


MINIMUM_AGE = 18


def create_user(name: str, email: str, age: int) -> dict | None:
    if age < MINIMUM_AGE:
        print("Usuário menor de idade.")
        return None

    if "@" not in email:
        print("E-mail inválido.")
        return None

    return {
        "name": name,
        "email": email,
        "age": age,
        "registered_at": datetime.now().isoformat(),
    }


def save_user(user: dict, filepath: str) -> None:
    users = []

    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as file:
            users = json.load(file)

    users.append(user)

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=2)

    print("Usuário salvo com sucesso.")


if __name__ == "__main__":
    user = create_user("Ana", "ana@email.com", 25)
    if user is not None:
        save_user(user, "usuarios.json")
