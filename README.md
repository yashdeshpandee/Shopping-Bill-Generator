# 🛒 Shopping Bill Generator

A simple console-based Python program that takes item details from the user, calculates the bill with GST, prints a formatted shopping bill, and reads the final amount aloud using text-to-speech.

This is a beginner project built to practise Python basics: variables, data types, operators, typecasting, strings, dictionaries, and modules.

---

## ✨ Features

- Takes the customer name and details of 3 items (name, price, quantity)
- Calculates each item's total, the subtotal, GST, and the final bill
- Generates a random bill number
- Prints today's date on the bill
- Shows the shop name from a separate settings file
- Stores items and their totals in a dictionary
- Speaks the final bill amount using `pyttsx3`

---

## 📁 Project Structure

```
Shopping-Bill-Generator/
├── shopping_bill.py   # Main program
├── shop_data.py       # Shop settings (shop name, GST rate)
└── README.md          # Project documentation
```

| File | Purpose |
|------|---------|
| `shopping_bill.py` | Takes input, calculates the bill, prints it, and speaks the total |
| `shop_data.py` | Stores fixed values that can be changed without touching the main code |

---

## 🛠️ Requirements

- Python 3.x
- `pyttsx3` (external library for text-to-speech)

`datetime` and `random` are built into Python, so they need no installation.

---

## ⚙️ Installation

1. Download or clone this project folder.
2. Open a terminal inside the folder.
3. Install the required library:

```powershell
python -m pip install pyttsx3
```

---

## ▶️ How to Run

```powershell
python shopping_bill.py
```

Always run `shopping_bill.py`, not `shop_data.py`.

---

## 🧾 Sample Output

**Input:**

```
Customer name: Yash
Item 1 name: Pen
Item 1 price: 10
Item 1 quantity: 2
Item 2 name: Book
Item 2 price: 150
Item 2 quantity: 2
Item 3 name: Bag
Item 3 price: 2
Item 3 quantity: 2
```

**Output:**

```
============================================
               SHOPPING BILL
             Yash General Store
============================================
Bill No:  9906 Date: 11-12-2026
Customer: Yash
============================================
Pen      10.0 X 2 = 20.0
Book     150.0 X 2 = 300.0
Bag      2.0 X 2 = 4.0
============================================
Subtotal:  324.0
GST 18%  : 58.32
Final Bill:  382.32
============================================
Items: {'Pen': 20.0, 'Book': 300.0, 'Bag': 4.0}
```

The program then says: *"Your final bill is 382.32 rupees. Thank you for shopping with us."*

---

## 🔧 Configuration

Shop settings live in `shop_data.py`:

```python
SHOP_NAME = "Yash General Store"
GST_RATE = 18
```

To change the shop name or GST rate, edit only this file. The bill updates automatically, including the GST label.

---

## 🧮 How the Bill Is Calculated

| Step | Formula |
|------|---------|
| Item total | `price × quantity` |
| Subtotal | `total1 + total2 + total3` |
| GST | `subtotal × GST_RATE ÷ 100` |
| Final bill | `subtotal + GST` |

---

## 📚 Python Concepts Used

| Concept | Where it is used |
|---------|------------------|
| Variables | Customer name, item details, totals |
| `input()` | Reading data from the user |
| Typecasting | `float()` for price, `int()` for quantity, `str()` for joining text |
| Arithmetic operators | `*`, `+`, `/` for totals and GST |
| Dictionary | `items` stores each item name and its total |
| String methods | `.center()` to centre the heading and shop name |
| String repetition | `"=" * 44` to draw lines |
| `round()` | Showing GST and final bill to 2 decimal places |
| Built-in modules | `datetime` (date), `random` (bill number) |
| External module | `pyttsx3` (text-to-speech) |
| Custom module | `shop_data.py`, imported with `import shop_data` |

---

## ⚠️ Common Errors and Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: No module named 'pyttsx3'` | Library not installed | `python -m pip install pyttsx3` |
| `ModuleNotFoundError: No module named 'shop_data'` | `shop_data.py` is in a different folder | Keep both files in the same folder |
| `ValueError: could not convert string to float` | Letters typed instead of a number | Enter only numbers for price and quantity |
| `TypeError: can only concatenate str (not "float") to str` | Joining text with a number | Wrap the number in `str()` |

---

## 🚀 Future Improvements

- Use `if / else` to give a discount on large purchases
- Use loops to accept any number of items instead of only 3
- Use functions to organise the calculations
- Save each bill to a `.txt` file
- Validate input so the program doesn't crash on wrong entries

---

## 👤 Author

**Yash**
Beginner Python project, built while learning Python fundamentals.