products = []
def add_product(products):
  print("Enter the products you use in your daily routine:")
  name = input("Product name:").strip()
  category = input("Product category:").strip().lower()
  active_ingredient = input("Active ingredient:").strip().lower()
  product = {"name": name, "category": category, "active_ingredient": active_ingredient}
  products.append(product)
def display_products(products):
  if not products:
        print("Your beauty bag is empty!")
        return 
  print("Your products:")
  for product in products:
    print(f"Name: {product['name']}, Category: {product['category']}, Active Ingredient: {product['active_ingredient']}")
conflicts = { "retinol": ["vitamin c", "benzoyl peroxide", "aha", "bha"] ,
             "vitamin c": ["retinol", "benzoyl peroxide", "aha", "bha"],
             "benzoyl peroxide": ["retinol", "vitamin c", "aha", "bha"],
             "aha": ["retinol", "vitamin c", "benzoyl peroxide", "bha"],
             "bha": ["retinol", "vitamin c", "benzoyl peroxide", "aha"]  }
def check_conflicts(products,conflicts):
  if not products:
        print("Your beauty bag is empty!")
        return
  found_conflict = False
  for i in range(len(products)):
    for j in range(i + 1, len(products)):
      ingredient1 = products[i]["active_ingredient"]
      ingredient2 = products[j]["active_ingredient"]
      if ingredient1 in conflicts and ingredient2 in conflicts[ingredient1]:
        print(f"Conflict detected between {products[i]['name']} and {products[j]['name']}.")
        found_conflict = True
  if not found_conflict:
     print("Your routine looks safe and glowy!")
skin_types = ["oily", "dry", "combination", "sensitive", "acne-prone"]
def suggest_routine(skin_types):
    print("Select your skin type:")
    for i, skintype in enumerate(skin_types, 1):
        print(f"{i}. {skintype}")
    choice = input("Enter the number corresponding to your skin type: ").strip()
    try:
        choice = int(choice)
        if 1 <= choice <= len(skin_types):
            selected_skin_type = skin_types[choice - 1]
            print(f"Suggested routine for {selected_skin_type} skin:")
            if selected_skin_type == "oily":
                print("1. Cleanser\n2. Toner\n3. Oil-free moisturizer\n4. Sunscreen")
            elif selected_skin_type == "dry":
                print("1. Hydrating cleanser\n2. Hydrating toner\n3. Rich moisturizer\n4. Sunscreen")
            elif selected_skin_type == "combination":
                print("1. Gentle cleanser\n2. Balancing toner\n3. Lightweight moisturizer\n4. Sunscreen")
            elif selected_skin_type == "sensitive":
                print("1. Gentle cleanser\n2. Soothing toner\n3. Fragrance-free moisturizer\n4. Sunscreen")
            elif selected_skin_type == "acne-prone":
                print("1. Salicilic acid cleanser\n2. Oil-free moisturizer\n3. Spot treatment\n4. Sunscreen")
        else:
            print("Invalid choice, please select a valid number.")
    except ValueError:
        print("Invalid input. Please enter a number.")
def main():
    while True:
        print("Glow-Up Routine Manager")
        print("1. Add a product")
        print("2. Display products")
        print("3. Check for conflicts")
        print("4. Suggest routine based on skin type")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_product(products)
        elif choice == "2":
            display_products(products)
        elif choice == "3":
            check_conflicts(products, conflicts)
        elif choice == "4":
            suggest_routine(skin_types)
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice, please try again.")
if __name__ == "__main__":
    main()
