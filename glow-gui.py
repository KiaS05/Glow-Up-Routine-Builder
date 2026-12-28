import tkinter as tk
from tkinter import messagebox, simpledialog
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # όταν τρέχει ως .exe
    except Exception:
        base_path = os.path.abspath(".")  # όταν τρέχει ως .py
    return os.path.join(base_path, relative_path)
products = []
conflicts = { "retinol": ["vitamin c", "benzoyl peroxide", "aha", "bha"] ,
             "vitamin c": ["retinol", "benzoyl peroxide", "aha", "bha"],
             "benzoyl peroxide": ["retinol", "vitamin c", "aha", "bha"],
             "aha": ["retinol", "vitamin c", "benzoyl peroxide", "bha"],
             "bha": ["retinol", "vitamin c", "benzoyl peroxide", "aha"]  }
skin_types = ["oily", "dry", "combination", "sensitive", "acne-prone"]
root = tk.Tk()
root.iconphoto(False, tk.PhotoImage(image=resource_path('glow-up.png')))
root.title("Glow Up Routine Builder")
root.geometry("420x500")
root.configure(bg="#f8c8dc")
tk.Label(root, text="Glow Up Routine Builder", font=("Courier", 20, "bold"), bg="#f8c8dc", fg="#5c2d50").pack(pady=20)
def gui_display_products():
     if not products:
        messagebox.showinfo("Beauty Bag", "Your beauty bag is empty!")
        return
     else:
        product_list = "\n".join([f"Name: {product['name']}, Category: {product['category']}, Active Ingredient: {product['active_ingredient']}" for product in products])
        messagebox.showinfo("Beauty Bag", f"Your products:\n{product_list}")
def gui_check_conflicts():
    if not products:
        messagebox.showinfo("Conflict Check", "Your beauty bag is empty!")
        return
    found_conflict = False
    conflict_messages = []
    for i in range(len(products)):
        for j in range(i + 1, len(products)):
            ingredient1 = products[i]["active_ingredient"]
            ingredient2 = products[j]["active_ingredient"]
            if ingredient1 in conflicts and ingredient2 in conflicts[ingredient1]:
                conflict_messages.append(f"Conflict detected between {products[i]['name']} and {products[j]['name']}.")
                found_conflict = True
    if found_conflict:
        messagebox.showinfo("Conflict Check", "\n".join(conflict_messages))
    else:
        messagebox.showinfo("Conflict Check", "Your routine looks safe and glowy!")
def gui_add_product():
    name = tk.simpledialog.askstring("Add Product", "Product name:")
    if not name:
        return
    category = tk.simpledialog.askstring("Add Product", "Product category:")
    if not category:
        return
    category = category.strip().lower()
    active_ingredient = tk.simpledialog.askstring("Add Product", "Active ingredient:")
    if not active_ingredient:
        return
    active_ingredient = active_ingredient.strip().lower()
    product = {"name": name, "category": category, "active_ingredient": active_ingredient}
    products.append(product)
    messagebox.showinfo("Add Product", f"Product '{name}' added successfully!")
def gui_suggest_routine():
    skin_type = tk.simpledialog.askstring("Suggest Routine", "Enter your skin type (oily, dry, combination, sensitive, acne-prone):")
    if not skin_type:
        return
    skin_type = skin_type.strip().lower()
    if skin_type not in skin_types:
        messagebox.showerror("Error", "Invalid skin type. Please enter one of the following: oily, dry, combination, sensitive, acne-prone.")
        return
    routine = ""
    if skin_type == "oily":
        routine = "1. Cleanser\n2. Toner\n3. Oil-free moisturizer\n4. Sunscreen"
    elif skin_type == "dry":
        routine = "1. Hydrating cleanser\n2. Hydrating toner\n3. Rich moisturizer\n4. Sunscreen"
    elif skin_type == "combination":
        routine = "1. Gentle cleanser\n2. Balancing toner\n3. Lightweight moisturizer\n4. Sunscreen"
    elif skin_type == "sensitive":
        routine = "1. Gentle cleanser\n2. Soothing toner\n3. Fragrance-free moisturizer\n4. Sunscreen"
    elif skin_type == "acne-prone":
        routine = "1. Salicilic acid cleanser\n2. Oil-free moisturizer\n3. Spot treatment\n4. Sunscreen"
    messagebox.showinfo("Suggested Routine", f"Suggested routine for {skin_type} skin:\n{routine}")
tk.Button(root, text="Add Product", width=25, bg="white", fg="#5c2d50", font=("Courier", 14), command=gui_add_product).pack(pady=10)
tk.Button(root, text="Display Products", width=25, bg="white", fg="#5c2d50", font=("Courier", 14), command=gui_display_products).pack(pady=10)
tk.Button(root, text="Check Conflicts", width=25, bg="white", fg="#5c2d50", font=("Courier", 14), command=gui_check_conflicts).pack(pady=10)
tk.Button(root, text="Suggest Routine", width=25, bg="white", fg="#5c2d50", font=("Courier", 14), command=gui_suggest_routine).pack(pady=10)
root.mainloop()
