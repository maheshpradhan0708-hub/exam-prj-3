# 💰 Bill Splitter App

A Python console program that splits a restaurant/group bill among multiple people, with optional tip calculation and the ability to run multiple calculations in one session.

---

## 🎯 Objective

To build a console-based, loop-driven application that helps a group of people quickly and fairly split a total bill — including an optional tip — and see exactly how much each person owes, with the option to repeat the calculation as many times as needed.

---

## 📋 Problem Statement

Design a program that:

- Repeatedly runs a bill-splitting calculation using a `while True` loop.
- Takes the **total bill amount** and the **number of people** sharing it as input.
- Asks the user whether they want to add a **tip**, and if so, takes the tip percentage.
- Calculates:
  - The **tip amount** (percentage of the total bill).
  - The **final bill** (original bill + tip).
  - The **amount each person must pay** (final bill ÷ number of people).
- Displays a clean **Bill Summary**.
- Asks the user if they'd like to perform another calculation, and shows a closing thank-you message when they're done.

---

## 🗺️ Program Flow

```
┌───────────────────────────────┐
│         START PROGRAM          │
│   (enters while True loop)     │
└───────────────┬─────────────────┘
                │
      ┌─────────▼─────────┐
      │  Print welcome     │◄─────────────────────┐
      │  banner             │                       │
      └─────────┬───────────┘                       │
                ▼                                    │
   Input: total bill amount                          │
                │                                    │
                ▼                                    │
   Input: number of people                           │
                │                                    │
                ▼                                    │
   Ask: "Add a tip? (yes/no)"                        │
                │                                    │
        ┌───────┴────────┐                           │
        ▼                ▼                           │
      "yes"             anything else                │
        │                │                           │
 Input: tip percentage    │                           │
 tip_amount = bill × %    │                           │
        └───────┬────────┘                           │
                ▼                                    │
   final_bill = bill + tip_amount                     │
   per_person = final_bill / people                   │
                │                                    │
                ▼                                    │
     Print Bill Summary                               │
     (Original / Tip / Final / Per Person)             │
                │                                    │
                ▼                                    │
  Ask: "Do another calculation? (yes/no)"             │
                │                                    │
        ┌───────┴────────┐                           │
        ▼                ▼                           │
      "yes" ─────────────┴──────► back to menu ───────┘
        │
        ▼
   anything else ("no")
        │
        ▼
   Print thank-you message
        │
        ▼
  (loop continues — see Known Issues)
```

---

## ⚙️ Features

| Step | Description |
|---|---|
| 1 | Enter total bill amount |
| 2 | Enter number of people splitting the bill |
| 3 | Optionally add a tip (percentage-based) |
| 4 | View a formatted bill summary (original, tip, final, per-person) |
| 5 | Repeat the calculation for another bill, any number of times |

---

## 🖥️ Sample Output

```
----------------------------------
Welcome To The Bill Spliter App!
----------------------------------
Enter total bill amount:777
Enter number of people: 4
Do you want to add tip? (yes/no): yes
Enter tip percentage: 15
------ Bill Summary ------
Original Bill : 777.0
Tip Amount    : 116.55
Final Bill    : 893.55
Each Person Pays : 223.3875

 Do another calculations? (yes/no): yes
----------------------------------
Welcome To The Bill Spliter App!
----------------------------------
Enter total bill amount: 888
Enter number of people: 4
Do you want to add tip? (yes/no): no
------ Bill Summary ------
Original Bill : 888.0
Tip Amount    : 0
Final Bill    : 888.0
Each Person Pays : 222.0

 Do another calculations? (yes/no): no
---thankyou for useing to the our bill spliter app---
```

---

## ▶️ How to Run

```bash
python p_exam.py
```

Follow the prompts to enter the bill amount, number of people, and (optionally) a tip percentage. Answer "yes" when asked to repeat, or anything else to see the closing message.

---

## 🐞 Known Issues & Suggested Fixes

1. **Loop never actually stops**
   When the user answers anything other than `"yes"`, the thank-you message prints — but there's no `break` statement, so the `while True` loop restarts anyway and asks for the bill amount again.
   → Fix: add `break` right after the thank-you message.

2. **No input validation**
   Non-numeric input for bill amount, people, or tip percentage will crash the program with a `ValueError`.
   → Fix: wrap inputs in `try/except` blocks.

3. **Division by zero risk**
   Entering `0` for number of people causes a `ZeroDivisionError`.
   → Fix: validate `people > 0` before dividing.

4. **No negative-value checks**
   Negative bill amount, people count, or tip percentage are accepted without warning.

5. **Unformatted currency output**
   Amounts print as raw floats (e.g. `223.3875`) instead of two-decimal currency format (e.g. `₹223.39`).
   → Fix: use f-strings like `f"{per_person:.2f}"`.

6. **Minor spelling**: "Spliter" → "Splitter", "useing" → "using" (cosmetic only).

---

## 🧠 Concepts Demonstrated

- `while True` loop for repeatable program flow
- Taking and converting user input (`float`, `int`)
- Conditional logic (`if / else`)
- Basic arithmetic (percentage calculation, division)
- Simple yes/no decision flow to control looping

---

## 👤 Author

**Author:** Mahesh
**Project:** Bill Splitter App
**Language:** Python 3.13
**Type:** Console Application / Beginner Assignment
