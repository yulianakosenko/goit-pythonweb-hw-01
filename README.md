# goit-pythonweb-hw-01

## 📌 Overview

This repository contains solutions for Homework 1 of the Python Web course.

The tasks demonstrate:

* Factory Design Pattern
* SOLID principles
* Usage of type hints
* Logging instead of print statements
* Code formatting with black

---

## 🧩 Task 1 — Factory Pattern

Implemented a flexible system for creating vehicles based on regional specifications.

### Key Features:

* Abstract base class `Vehicle`
* Concrete classes: `Car`, `Motorcycle`
* Abstract factory: `VehicleFactory`
* Concrete factories:

  * `USVehicleFactory`
  * `EUVehicleFactory`

### Goal:

Decouple object creation from business logic and allow easy extension for new regions.

---

## 📚 Task 2 — SOLID Principles

Refactored a simple library management system according to SOLID principles.

### Applied Principles:

* **SRP** — `Book` class handles only data
* **OCP** — `Library` can be extended without modification
* **LSP** — `Library` can be replaced via `LibraryInterface`
* **ISP** — clean interface with required methods only
* **DIP** — `LibraryManager` depends on abstraction

---

## ⚙️ Setup

Create and activate virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install black
```

---

## ▶️ Run

```bash
python task1_factory.py
python task2_solid.py
```

---

## 🎨 Code Formatting

```bash
black .
```

---

## 📁 Project Structure

```
goit-pythonweb-hw-01/
│
├── task1_factory.py
├── task2_solid.py
└── README.md
```

---

## ✅ Requirements

* Python 3.10+
* Logging used instead of print
* Type hints applied
* Code formatted with black

---

## 🚀 Author

Yuliya Kostenko
