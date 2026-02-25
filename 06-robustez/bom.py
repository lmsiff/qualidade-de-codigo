import csv
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def process_sales(filepath: str) -> float | None:
    path = Path(filepath)

    if not path.exists():
        logger.error("Arquivo não encontrado: %s", filepath)
        return None

    if path.suffix.lower() != ".csv":
        logger.error("Formato inválido. Esperado: .csv | Recebido: %s", path.suffix)
        return None

    total = 0.0
    skipped_rows = 0

    try:
        with open(path, encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if "valor" not in (reader.fieldnames or []):
                logger.error("Coluna 'valor' não encontrada no arquivo CSV.")
                return None

            for row_number, row in enumerate(reader, start=2):
                raw_value = row.get("valor", "").strip()
                try:
                    total += float(raw_value)
                except ValueError:
                    logger.warning("Valor inválido na linha %d: '%s' — ignorado.", row_number, raw_value)
                    skipped_rows += 1

    except PermissionError:
        logger.error("Sem permissão para ler o arquivo: %s", filepath)
        return None

    if skipped_rows:
        logger.warning("%d linha(s) ignorada(s) por valores inválidos.", skipped_rows)

    logger.info("Processamento concluído. Total: R$ %.2f", total)
    return total


if __name__ == "__main__":
    demo_path = "vendas_demo.csv"
    with open(demo_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["produto", "valor"])
        writer.writerows([["A", "100.50"], ["B", "200.00"], ["C", "INVALIDO"], ["D", "50.00"]])

    result = process_sales(demo_path)
    if result is not None:
        print(f"Total de vendas: R$ {result:.2f}")

    process_sales("nao_existe.csv")
    process_sales("dados.txt")
