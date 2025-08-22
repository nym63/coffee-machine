# ☕ Coffee Machine Project

This repository contains two versions of a Coffee Machine simulation built in Python.  
It was developed as part of the "100 Days of Code: The Complete Python Pro Bootcamp" course.  

---

## 🚀 Versions

### 1️⃣ Basic Version
- Procedural approach using **functions** and **dictionaries**.
- Manages drinks, resources, and payments without classes.
- Located in `basic_version/main.py`.

### 2️⃣ OOP Version
- **Object-Oriented Programming (OOP)** approach.
- Modular design using classes: `MenuItem`, `Menu`, `CoffeeMaker`, `MoneyMachine`.
- Located in `oop_version/` folder.
- Benefits:
  - Clear separation of concerns.
  - Easier to extend (add new drinks or features).
  - More maintainable code.

---

## ✨ Features
- Offers multiple drinks: espresso, latte, cappuccino.
- Tracks available resources (water, milk, coffee).
- Handles coin input and calculates cost.
- Deducts resources after a purchase.
- Prints reports of resources and profits.

---

## ⚙️ How to Run

### Basic Version
```bash
cd basic_version
python main.py
```

### OOP Version
```bash
cd oop_version
python main.py
```

---

## 🛠️ Requirements
- Python 3.x
- No external libraries required for basic or OOP version.

---

## 🌟 Future Improvements
- Add more drinks and custom recipes.
- Save profits and resources between runs.
- Add a graphical user interface (GUI) using Tkinter or PyQt.

---

## 📂 Project Structure
```
CoffeeMachine/
│── basic_version/
│   └── main.py
│── oop_version/
│   ├── main.py
│   ├── menu.py
│   ├── coffee_maker.py
│   └── money_machine.py
└── README.md
```

---

## 🧾 License
This project is for educational purposes as part of a Python course.
