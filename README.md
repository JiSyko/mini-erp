# Mini ERP – Inventory Management System

A simple inventory management application built with Python and SQLite, featuring both a command-line interface (CLI) and a graphical user interface (GUI).

[English](README.md) | [Ελληνικά](README.el.md)

## Overview

Mini ERP is an inventory management application designed to manage a product inventory.

The project includes two interfaces:

- **Command-Line Interface:** A text-based application implemented in `main.py`.
- **Graphical User Interface:** A desktop application built with Tkinter, implemented in `gui.py`.

Both interfaces use the same SQLite database and share the database operations implemented in `database.py`.

The project was developed as a learning project to practice Python programming, GUI development, database integration, application structure, and automated testing.

## Features

### Product Management
- View all products.
- Add new products to the inventory.
- Search products by name.
- Update product prices and stock quantities.
- Delete products with confirmation.

### Inventory Management
- Generate low-stock reports (stock quantity ≤ 5).
- Sort products by ID, name, price, and stock.
- Toggle between ascending and descending sorting.
- Preserve the selected sorting order when refreshing the GUI table.

### GUI Features
- Desktop interface built with Tkinter and ttk.
- Interactive product table using Treeview.
- Automatic product selection.
- Scrollable inventory table.
- Alternating row colors for improved readability.
- Input validation and user-friendly messages.

### Data Management
- Validate user input.
- Handle database errors.
- Store product information using SQLite.
- Use parameterized SQL queries.
- Apply database constraints to prevent negative prices and stock quantities.

## Application Architecture

The CLI and GUI applications share the same database layer.

```mermaid
flowchart TD
    User["User"]

    subgraph Applications["Application Interfaces"]
        CLI["main.py<br/>Command-Line Interface"]
        GUI["gui.py<br/>Tkinter GUI"]
    end

    subgraph DatabaseLayer["Shared Database Layer"]
        DB["database.py<br/>Database Operations"]
        SQLite[("mini_erp.db<br/>SQLite Database")]
    end

    User --> CLI
    User --> GUI
    CLI --> DB
    GUI --> DB
    DB --> SQLite
```

### GUI Application Workflow

The following diagram illustrates the workflow of the Tkinter application.

```mermaid
flowchart TD
    Start["User selects an operation"] --> Action{"Selected operation"}

    Action --> AddUpdate["Add / Update Product"]
    Action --> Delete["Delete Product"]
    Action --> Search["Search Products"]
    Action --> View["Show All / Low Stock"]

    AddUpdate --> Validate["Validate input"]
    Validate --> Valid{"Input valid?"}

    Valid -->|No| Warning["Display validation warning"]
    Valid -->|Yes| WriteDB["Execute database operation"]

    Delete --> Selected["Check selected product"]
    Selected --> Confirm{"User confirms deletion?"}
    Confirm -->|No| Cancel["Cancel operation"]
    Confirm -->|Yes| WriteDB

    Search --> ReadDB["Execute database query"]
    View --> ReadDB

    WriteDB --> Result["Database response"]
    ReadDB --> Result

    Result --> Success{"Operation successful?"}
    Success -->|No| Error["Display relevant message"]
    Success -->|Yes| Refresh["Update Treeview"]

    Refresh --> Display["Display products,<br/>sorting and row colors"]
```

## Project Structure

```text
Mini-ERP/
│
├── main.py                 # Command-line application
├── gui.py                  # Tkinter graphical application
├── database.py             # Database connection and operations
├── database_practice.py    # Additional database practice
├── test_database.py        # Automated database tests
│
├── mini_erp.db             # SQLite database
│
├── README.md               # English documentation
├── README.el.md            # Greek documentation
└── .gitignore              # Git ignore configuration
```

## Database

The application uses an SQLite database with a `Products` table containing:

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Unique product ID (Primary Key, Auto Increment) |
| `name` | TEXT | Product name |
| `price` | REAL | Product price |
| `stock` | INTEGER | Available stock |

Database constraints prevent negative prices and stock quantities.

The database and required table are initialized automatically when the application starts.

Automated tests use a separate test database named `test_mini_erp.db`, keeping test data isolated from the main application database.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic and input validation |
| Tkinter / ttk | Graphical user interface |
| SQLite | Database management and data persistence |
| SQL | Database queries and CRUD operations |
| unittest | Automated database testing |
| Git / GitHub | Version control and project hosting |

## Installation & Usage

### Requirements

- Python 3.x
- Tkinter (included with Python installations that provide Tk support)
- SQLite (accessed through Python's built-in `sqlite3` module)

No external Python packages are required.

### Run the GUI Application

Open the project folder in a terminal and execute:

```bash
py gui.py
```

### Run the Command-Line Application

To use the original command-line interface, execute:

```bash
py main.py
```

The database and required table are initialized automatically when either application starts.

## Automated Tests

Run the automated tests with:

```bash
py -m unittest -v
```

The test suite covers:

- Product creation and retrieval.
- Product searching.
- Product updates and deletion.
- Handling of non-existent product IDs.
- Low-stock reporting.
- Rejection of negative prices and stock quantities.
- Acceptance of zero price and stock values.

**Current test suite: 13 test cases – all passing.**

### Test Database Workflow

```mermaid
flowchart LR
    Tests["test_database.py<br/>13 unit tests"]
    Module["database.py"]
    TestDB[("test_mini_erp.db<br/>Isolated test database")]

    Tests --> Module
    Module --> TestDB
```

## Project Status

**Version 1.0 – Completed!**

This is an educational and portfolio project developed to practice Python application development, GUI programming, SQLite database integration, application organization, and automated testing.