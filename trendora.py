# ==================================================
# TRENDORA - SMART FASHION STORE MANAGEMENT SYSTEM
# One Destination. Every Style.
# ==================================================


# ---------------- DISPLAY MAIN MENU ----------------

def display_menu():
    print("\n====================================")
    print("       TRENDORA FASHION STORE")
    print("====================================")
    print("1. Men")
    print("2. Women")
    print("3. Kids")
    print("4. Generate Final Bill")
    print("5. Exit")
    print("====================================")
    print("Select multiple categories separated by commas.")


# ---------------- MEN COLLECTION ----------------

def men_collection():

    total = 0
    items = []

    while True:
        print("\n---------- MEN COLLECTION ----------")
        print("1. Shirts       - Rs. 800")
        print("2. Jeans        - Rs. 1500")
        print("3. T-Shirts     - Rs. 500")
        print("4. Jackets      - Rs. 2000")
        print("0. Finish Men Shopping")

        choice = input("\nSelect your item: ")

        if choice == "0":
            break

        elif choice == "1":
            item = "Shirts"
            price = 800

        elif choice == "2":
            item = "Jeans"
            price = 1500

        elif choice == "3":
            item = "T-Shirts"
            price = 500

        elif choice == "4":
            item = "Jackets"
            price = 2000

        else:
            print("Invalid choice! Please select again.")
            continue

        quantity = input("Enter quantity: ")

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Invalid quantity! Please enter a positive number.")
            continue

        quantity = int(quantity)
        amount = price * quantity

        total = total + amount
        items.append((item, quantity, amount))

        print(item, "added successfully!")
        print("Amount: Rs.", amount)

    return total, items


# ---------------- WOMEN COLLECTION ----------------

def women_collection():

    total = 0
    items = []

    while True:
        print("\n---------- WOMEN COLLECTION ----------")
        print("1. Sarees       - Rs. 2000")
        print("2. Dresses      - Rs. 1500")
        print("3. Tops         - Rs. 700")
        print("4. Jeans        - Rs. 1200")
        print("0. Finish Women Shopping")

        choice = input("\nSelect your item: ")

        if choice == "0":
            break

        elif choice == "1":
            item = "Sarees"
            price = 2000

        elif choice == "2":
            item = "Dresses"
            price = 1500

        elif choice == "3":
            item = "Tops"
            price = 700

        elif choice == "4":
            item = "Jeans"
            price = 1200

        else:
            print("Invalid choice! Please select again.")
            continue

        quantity = input("Enter quantity: ")

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Invalid quantity! Please enter a positive number.")
            continue

        quantity = int(quantity)
        amount = price * quantity

        total = total + amount
        items.append((item, quantity, amount))

        print(item, "added successfully!")
        print("Amount: Rs.", amount)

    return total, items


# ---------------- KIDS COLLECTION ----------------

def kids_collection():

    total = 0
    items = []

    while True:
        print("\n---------- KIDS COLLECTION ----------")
        print("1. Tops with Pants - Rs. 1000")
        print("2. Frocks          - Rs. 800")
        print("3. T-Shirts        - Rs. 400")
        print("4. Jeans           - Rs. 600")
        print("0. Finish Kids Shopping")

        choice = input("\nSelect your item: ")

        if choice == "0":
            break

        elif choice == "1":
            item = "Tops with Pants"
            price = 1000

        elif choice == "2":
            item = "Frocks"
            price = 800

        elif choice == "3":
            item = "T-Shirts"
            price = 400

        elif choice == "4":
            item = "Jeans"
            price = 600

        else:
            print("Invalid choice! Please select again.")
            continue

        quantity = input("Enter quantity: ")

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Invalid quantity! Please enter a positive number.")
            continue

        quantity = int(quantity)
        amount = price * quantity

        total = total + amount
        items.append((item, quantity, amount))

        print(item, "added successfully!")
        print("Amount: Rs.", amount)

    return total, items


# ---------------- GENERATE FINAL BILL ----------------

def generate_bill(men_items, women_items, kids_items):

    print("\n====================================")
    print("          TRENDORA FINAL BILL")
    print("====================================")

    men_total = 0
    women_total = 0
    kids_total = 0

    # MEN CATEGORY BILL

    print("\n---------- MEN CATEGORY BILL ----------")

    if len(men_items) == 0:
        print("No items purchased.")

    for item, quantity, amount in men_items:
        print(item, "x", quantity, "=", "Rs.", amount)
        men_total = men_total + amount

    print("Men Subtotal: Rs.", men_total)

    # WOMEN CATEGORY BILL

    print("\n---------- WOMEN CATEGORY BILL ----------")

    if len(women_items) == 0:
        print("No items purchased.")

    for item, quantity, amount in women_items:
        print(item, "x", quantity, "=", "Rs.", amount)
        women_total = women_total + amount

    print("Women Subtotal: Rs.", women_total)

    # KIDS CATEGORY BILL

    print("\n---------- KIDS CATEGORY BILL ----------")

    if len(kids_items) == 0:
        print("No items purchased.")

    for item, quantity, amount in kids_items:
        print(item, "x", quantity, "=", "Rs.", amount)
        kids_total = kids_total + amount

    print("Kids Subtotal: Rs.", kids_total)

    # OVERALL TOTAL

    total = men_total + women_total + kids_total

    print("\n====================================")
    print("Overall Total: Rs.", total)

    # DISCOUNT CALCULATION

    if total > 5000:
        discount = total * 15 / 100
    else:
        discount = 0

    final_amount = total - discount

    print("Discount (15%): Rs.", discount)
    print("------------------------------------")
    print("Final Amount: Rs.", final_amount)

    print("====================================")
    print("Thank you for shopping with TRENDORA!")


# ---------------- MAIN PROGRAM ----------------

men_items = []
women_items = []
kids_items = []

while True:

    display_menu()

    choice = input("\nEnter your category choices: ").strip()

    if choice == "4":

        generate_bill(men_items, women_items, kids_items)

    elif choice == "5":

        print("\nThank you for visiting TRENDORA!")
        break

    else:

        categories = choice.split(",")
        valid = True

        # VALIDATE CATEGORY SELECTIONS

        for i in range(len(categories)):

            categories[i] = categories[i].strip()

            if categories[i] not in ["1", "2", "3"]:
                valid = False

        if not valid:

            print("\nInvalid selection! Please try again.")

        else:

            # PROCESS SELECTED CATEGORIES IN ORDER

            if "1" in categories:
                men_total, new_items = men_collection()
                men_items.extend(new_items)

            if "2" in categories:
                women_total, new_items = women_collection()
                women_items.extend(new_items)

            if "3" in categories:
                kids_total, new_items = kids_collection()
                kids_items.extend(new_items)

            print("\nShopping completed!")
            print("Returning to Main Menu...")