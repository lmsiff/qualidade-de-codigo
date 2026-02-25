import smtplib
from typing import Callable

SMTP_HOST = "smtp.empresa.com"
SMTP_PORT = 587
SENDER_EMAIL = "user@empresa.com"
SENDER_PASSWORD = "senha123"


def format_report(title: str, rows: list[tuple], row_formatter: Callable, total_label: str, total_value) -> str:
    lines = [title, "=" * 30]
    for row in rows:
        lines.append(row_formatter(row))
    lines.append(f"{total_label}: {total_value}")
    return "\n".join(lines)


def format_currency_row(row: tuple) -> str:
    name, value = row
    return f"{name}: R$ {value:.2f}"


def format_quantity_row(row: tuple) -> str:
    name, qty = row
    return f"{name}: {qty} unidades"


def send_email(to_address: str, subject: str, body: str) -> None:
    message = f"Subject: {subject}\n\n{body}"
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, to_address, message)
    print(f"E-mail enviado para {to_address}: {subject}")


def send_sales_report(sales: list[tuple], recipient: str) -> None:
    total = sum(value for _, value in sales)
    body = format_report(
        title="Relatório de Vendas",
        rows=sales,
        row_formatter=format_currency_row,
        total_label="Total",
        total_value=f"R$ {total:.2f}",
    )
    send_email(recipient, "Relatório de Vendas", body)


def send_inventory_report(inventory: list[tuple], recipient: str) -> None:
    total = sum(qty for _, qty in inventory)
    body = format_report(
        title="Relatório de Estoque",
        rows=inventory,
        row_formatter=format_quantity_row,
        total_label="Total",
        total_value=f"{total} unidades",
    )
    send_email(recipient, "Relatório de Estoque", body)


if __name__ == "__main__":
    RECIPIENT = "gestor@empresa.com"

    sales = [("Produto A", 100), ("Produto B", 200)]
    send_sales_report(sales, RECIPIENT)

    inventory = [("Produto A", 50), ("Produto B", 0)]
    send_inventory_report(inventory, RECIPIENT)
