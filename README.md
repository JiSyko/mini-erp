Mini ERP – Inventory Management System

A simple inventory management application built with Python and SQLite.

Overview

Mini ERP is a command-line application designed to manage a product inventory. It allows users to add, view, search, update, and delete products while keeping all information stored in an SQLite database.

The project was developed as a learning project to practice Python programming, database integration, application structure, and automated testing.

Features:
.View all products.
.Add new products to the inventory.
.Search products by name.
.Update product prices and stock quantities.
.Delete products.
.Generate low-stock reports.
.Validate user input.
.Handle database errors.
.Store product information using SQLite.
.Technologies
.Python – Application logic and input validation.
.SQLite – Database management and data persistence.
.Unittest – Automated database testing.

Project Structure:

Mini-ERP/
├── main.py
├── database.py
├── database_practice.py
├── test_database.py
└── mini_erp.db

Database:

The application uses an SQLite database with a Products table containing:
Column
Type
Description
id
INTEGER
Unique product ID
name
TEXT
Product name
price
REAL
Product price
stock
INTEGER
Available stock
Database constraints prevent negative prices and stock quantities.

Installation & Usage:

Make sure Python is installed.

Clone or download the repository.

Open the project folder in a terminal.

Run the application:

py main.py

The database and required table are initialized automatically when the application starts.


Automated Tests
Run the automated tests with:

py -m unittest -v

The test suite covers product creation, retrieval, searching, updating, deletion, low-stock reporting, and validation of database constraints.

Project Status:

Version 1.0 – Completed!

This is an educational project developed to practice Python application development and SQLite database integration.