import sqlite3
from dataclasses import dataclass
from pathlib import Path


DB_PATH = Path("produtos.db")


@dataclass
class Product:
    name: str
    price: float
    stock: int


class ProductRepository:
    def __init__(self, db_path: Path = DB_PATH):
        self._conn = sqlite3.connect(str(db_path))
        self._conn.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self) -> None:
        self._conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id    INTEGER PRIMARY KEY AUTOINCREMENT,
                name  TEXT    NOT NULL UNIQUE,
                price REAL    NOT NULL,
                stock INTEGER NOT NULL
            )
        """)
        self._conn.execute("CREATE INDEX IF NOT EXISTS idx_name ON products (name)")
        self._conn.commit()

    def add(self, product: Product) -> None:
        try:
            self._conn.execute(
                "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
                (product.name, product.price, product.stock),
            )
            self._conn.commit()
            print(f"Produto '{product.name}' adicionado.")
        except sqlite3.IntegrityError:
            raise ValueError(f"Produto '{product.name}' já existe.")

    def find_by_name(self, name: str) -> Product | None:
        row = self._conn.execute(
            "SELECT name, price, stock FROM products WHERE name = ?", (name,)
        ).fetchone()
        return Product(**dict(row)) if row else None

    def find_low_stock(self, minimum: int) -> list[Product]:
        rows = self._conn.execute(
            "SELECT name, price, stock FROM products WHERE stock < ?", (minimum,)
        ).fetchall()
        return [Product(**dict(row)) for row in rows]

    def close(self) -> None:
        self._conn.close()


if __name__ == "__main__":
    repo = ProductRepository()

    repo.add(Product("Teclado", 250.0, 10))
    repo.add(Product("Mouse", 120.0, 3))
    repo.add(Product("Monitor", 1500.0, 0))

    print(repo.find_by_name("Mouse"))
    print(repo.find_low_stock(5))

    repo.close()
