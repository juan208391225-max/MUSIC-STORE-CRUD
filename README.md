```
# 🎵 Music Store Management System (CLI &amp; Dual Persistence)

A feature-rich, modular **inventory and sales management system** developed in **Python**. Built with a **dual persistence architecture**, the system seamlessly integrates **MySQL relational database operations** alongside an automatic **JSON file fallback system**, ensuring fault-tolerant data management, parameterized SQL security, and automated schema initialization.

---

## 🌟 Key Features

The application delivers **10 core business operations** accessed through an interactive CLI dashboard:

1. **Add Product:** Register new items with unique codes, names, categories, brands, prices, and initial stock quantities.
2. **Product Details:** Query specific products by code with real-time **Low Stock alerts** (`MIN_STOCK = 5`).
3. **Inventory Listing:** Display the full catalog with unit subtotals, total inventory monetary valuation, and flagged low-stock items.
4. **Update Product:** Edit existing product metadata (name, category, brand, price, quantity) with input validation.
5. **Delete Product:** Remove products safely with deletion confirmation prompts.
6. **Record a Sale:** Process customer transactions with real-time stock deduction, automated date stamping (`DD/MM/YYYY`), total revenue calculation, and inventory threshold warnings.
7. **Total Sales Analytics:** Track daily transaction volume and revenue alongside cumulative historical metrics.
8. **Sales Breakdown by Product:** View aggregate units sold and revenue generated per product.
9. **Category Filtering:** Filter inventory by category with count summaries.
10. **Best-Selling Product:** Identify top-performing products by volume, with tie-breaking logic.

---

## 🏗️ Architecture &amp; Dual Persistence

The core engine features an intelligent **Unified Persistence Layer** bridging relational databases and structured file storage:

- **MySQL Relational Storage (Primary Mode):**
  - **Automated Schema Provisioning:** Executes `init_mysql_schema()` on startup to create the `music_store_db` database and tables (`products` and `sales_history`) if they do not exist.
  - **Relational Integrity:** Implements primary keys (`code` in `products`, auto-increment `id` in `sales_history`).
  - **Security &amp; Concurrency:** Uses parameterized queries (`%s`) to prevent SQL injection and `ON DUPLICATE KEY UPDATE` for clean upserts.
  - **Environment Configuration:** Supports environment variables (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`).
- **JSON Storage Engine (Fallback Mode):**
  - If MySQL is offline or disconnected, the system automatically degrades gracefully to `products.json` and `sales_history.json`, allowing uninterrupted operation.

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Database Engine:** MySQL 8.0 (WampServer / DataGrip)
- **Database Driver:** `mysql-connector-python`
- **Data Formats:** JSON &amp; SQL

---

## 📁 Repository Structure

```

MUSIC-STORE-CRUD/ ├── main.py # Main CLI execution logic &amp; persistence handler ├── products.json # JSON data store for inventory (Fallback mode) ├── sales\_history.json # JSON data store for sales logs (Fallback mode) └── README.md # Technical documentation

```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+** installed.
- **MySQL Server** (via WampServer, XAMPP, or standalone MySQL).
- Python MySQL connector:
  ```bash
  pip install mysql-connector-python

```

### Running the Application

1. **Clone the repository:**

```
git clone [suspicious link removed]
cd MUSIC-STORE-CRUD

```

1. **Run the main script:**

```
python main.py

```

1. **Select Storage Backend:**
  * Option `1`: Use **JSON files** (`products.json` / `sales_history.json`).
  * Option `2`: Connect to **MySQL database** (Make sure WampServer / MySQL is running on port `3306`).

---

## 🎯 Developer Profile

Developed by **Juan Salazar** as part of a software engineering learning roadmap (SENA Software Programming Technical Program &amp; GKS Scholarship Candidate portfolio). Demonstrates proficiency in CLI system engineering, relational database design, Python file persistence, and resilient architecture.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
