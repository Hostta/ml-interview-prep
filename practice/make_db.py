"""Генерирует учебную БД practice/shop.db (SQLite) и CSV-копии для Pandas.

Запуск: python practice/make_db.py
Данные детерминированы (seed=42), поэтому задачи и ответы воспроизводимы.

Таблицы:
  customers(customer_id, name, city, signup_date)
  products(product_id, name, category, price)
  orders(order_id, customer_id, order_date, status)        status: paid / cancelled / pending
  order_items(order_id, product_id, quantity, unit_price)
"""
import csv
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
HERE = Path(__file__).resolve().parent
DB = HERE / "shop.db"
CSV_DIR = HERE / "csv"

cities = ["Москва", "Санкт-Петербург", "Казань", "Новосибирск", "Екатеринбург"]
first = ["Анна", "Иван", "Мария", "Пётр", "Ольга", "Алексей", "Елена", "Дмитрий",
         "Наталья", "Сергей", "Ирина", "Андрей", "Татьяна", "Максим", "Юлия"]
catalog = {
    "Электроника": [("Наушники", 4990), ("Мышь", 1490), ("Клавиатура", 3990),
                    ("Монитор", 18990), ("Powerbank", 2490)],
    "Книги": [("Python для анализа", 1890), ("SQL с нуля", 990),
              ("ML на практике", 2490), ("Статистика", 1290)],
    "Дом": [("Кружка", 490), ("Лампа", 2990), ("Плед", 1990), ("Чайник", 3490)],
    "Спорт": [("Коврик", 1590), ("Гантели", 4490), ("Бутылка", 690)],
}

customers = []
start = date(2025, 1, 1)
for cid in range(1, 41):
    name = f"{random.choice(first)} {cid}"
    city = random.choice(cities)
    signup = start + timedelta(days=random.randint(0, 300))
    customers.append((cid, name, city, signup.isoformat()))

products = []
pid = 1
for cat, items in catalog.items():
    for name, price in items:
        products.append((pid, name, cat, price))
        pid += 1
products.append((pid, "Снятый с продажи товар", "Дом", 990))  # ни разу не продан

orders, items = [], []
oid = 1
for cid, _, _, signup in customers:
    if cid in (39, 40):  # клиенты без заказов — для анти-join
        continue
    n = random.choice([1, 1, 2, 3, 4, 6])
    d0 = date.fromisoformat(signup)
    for _ in range(n):
        od = d0 + timedelta(days=random.randint(0, 330))
        if od > date(2026, 10, 31):
            od = date(2026, 10, 31)
        status = random.choices(["paid", "cancelled", "pending"], [0.75, 0.15, 0.10])[0]
        orders.append((oid, cid, od.isoformat(), status))
        for p in random.sample(products[:-1], random.randint(1, 3)):
            items.append((oid, p[0], random.randint(1, 3), p[3]))
        oid += 1

if DB.exists():
    DB.unlink()
con = sqlite3.connect(DB)
con.executescript("""
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT, signup_date TEXT);
CREATE TABLE products(product_id INTEGER PRIMARY KEY, name TEXT, category TEXT, price INTEGER);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers,
                    order_date TEXT, status TEXT);
CREATE TABLE order_items(order_id INTEGER REFERENCES orders, product_id INTEGER REFERENCES products,
                         quantity INTEGER, unit_price INTEGER);
""")
con.executemany("INSERT INTO customers VALUES (?,?,?,?)", customers)
con.executemany("INSERT INTO products VALUES (?,?,?,?)", products)
con.executemany("INSERT INTO orders VALUES (?,?,?,?)", orders)
con.executemany("INSERT INTO order_items VALUES (?,?,?,?)", items)
con.commit()

CSV_DIR.mkdir(exist_ok=True)
for table in ["customers", "products", "orders", "order_items"]:
    cur = con.execute(f"SELECT * FROM {table}")
    with open(CSV_DIR / f"{table}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([c[0] for c in cur.description])
        w.writerows(cur.fetchall())
con.close()
print(f"customers={len(customers)} products={len(products)} orders={len(orders)} items={len(items)}")
