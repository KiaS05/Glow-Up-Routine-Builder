# ✨ GlowUp Routine Builder 🧴💗

A cute and interactive command-line skincare tracker built with Python! **GlowUp Routine Builder** helps you organize your beauty bag, detect conflicting active ingredients before they irritate your skin, and get personalized routine suggestions based on your skin type.

![Python](https://img.shields.io/badge/Python-3.x-ff69b4?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-ffb6c1?style=for-the-badge)

---

## 🌸 Features

- **➕ Add Products:** Save your skincare products along with their category and active ingredient.
- **👜 View Your Beauty Bag:** Display all the products currently in your routine in a clean, readable list.
- **⚠️ Conflict Checker:** Automatically scans your products to warn you if you are mixing incompatible active ingredients (e.g., *Retinol* + *Vitamin C* or *AHA/BHA*).
- **💆‍♀️ Skin Type Recommendations:** Get a curated AM/PM routine tailored to your skin type (`oily`, `dry`, `combination`, or `sensitive`).
- **🛡️ Safe Input Handling:** Handles invalid menu choices and typos smoothly without crashing.

---

## 🧠 Python Concepts Used

This project was built to practice and demonstrate core Python fundamentals:

- **Functions & Modularity:** Organized into clear, single-responsibility functions (`add_product`, `display_products`, `check_conflicts`, `suggest_routine`, `main`).
- **Data Structures:** Lists of dictionaries for storing products, and a dictionary mapping active ingredients to their conflict lists.
- **Loops & Control Flow:** `while True` menu loop, nested `for` loops for pairwise ingredient comparison, and `if / elif / else` logic.
- **Error Handling:** `try / except ValueError` blocks for robust user input validation.
- **String Methods & Formatting:** `.strip()`, `.lower()`, and f-strings for clean data matching and output.

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/KiaS05/Glow-Up-Routine-Builder.git](https://github.com/KiaS05/Glow-Up-Routine-Builder.git)
