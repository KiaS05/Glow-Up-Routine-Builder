# ✨ GlowUp Routine Builder 🧴💗

A cute and interactive skincare tracker built with Python! **GlowUp Routine Builder** helps you organize your beauty bag, detect conflicting active ingredients before they irritate your skin, and get personalized routine suggestions based on your skin type.

Available in **two versions**:
- 🖥️ **CLI Version** (`glow-up.py`) — classic command-line interface.
- 🎀 **GUI Version** (`glow-gui.py`) — aesthetic pastel-pink desktop window built with `tkinter`!

![Python](https://img.shields.io/badge/Python-3.x-ff69b4?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-f8c8dc?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-ffb6c1?style=for-the-badge)

---

## 🌸 Features

- **➕ Add Products:** Save your skincare products along with their category and active ingredient.
- **👜 View Your Beauty Bag:** Display all the products currently in your routine in a clean, readable list or pop-up window.
- **⚠️ Conflict Checker:** Automatically scans your products to warn you if you are mixing incompatible active ingredients (e.g., *Retinol* + *Vitamin C* or *AHA/BHA*).
- **💆‍♀️ Skin Type Recommendations:** Get a curated AM/PM routine tailored to your skin type (`oily`, `dry`, `combination`, or `sensitive`).
- **🛡️ Safe Input Handling:** Handles invalid menu choices, typos, and cancelled pop-ups smoothly without crashing.

---

## 🧠 Python Concepts Used

This project was built to practice and demonstrate core Python fundamentals and desktop GUI development:

- **GUI Development (`tkinter`):** Custom pastel-pink window styling, `Label` & `Button` widgets, `.pack()` layout management, and interactive pop-ups with `messagebox` & `simpledialog`.
- **Functions & Modularity:** Organized into clear, single-responsibility functions for both CLI and GUI workflows.
- **Data Structures:** Lists of dictionaries for storing products, and a dictionary mapping active ingredients to their conflict lists.
- **Loops & Control Flow:** `while True` menu loop, nested `for` loops for pairwise ingredient comparison, and `if / elif / else` logic.
- **Error Handling:** `try / except ValueError` blocks and `None` checks for robust user input validation.
- **String Methods & Formatting:** `.strip()`, `.lower()`, `.join()`, and f-strings for clean data matching and output.

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/KiaS05/Glow-Up-Routine-Builder.git
   cd Glow-Up-Routine-Builder
   python glow-up.py
   ```
---

## 📸 Preview
<img width="3060" height="2302" alt="20261224_193538" src="https://github.com/user-attachments/assets/3c99e2d4-89f0-4c48-b84a-84b1173f7a2b" />


