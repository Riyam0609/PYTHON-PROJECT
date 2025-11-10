# ----------------------- Pharmacy/Medical Billing  System: ------------------------------

print("------- WELCOME TO SHREE MEDICAL STORE ----------------")
print("--------- Please select a medicine from the list below -----------")

bill = []  # Store items: (name, qty, price)

Medicines = {
    "101": ("Paracetamol 500mg", 25),
    "102": ("Combiflam Tablet", 35),
    "103": ("Crocin Advance", 28),
    "104": ("Dolo 650", 30),
    "105": ("Calpol Syrup (Kids)", 48),

    "201": ("Azithromycin 500mg", 120),
    "202": ("Amoxicillin 250mg", 65),
    "203": ("Cefixime 200mg", 140),

    "301": ("Gelusil Syrup", 95),
    "302": ("Digene Tablet", 22),
    "303": ("ORS Packet", 20),

    "401": ("Bandage Roll", 30),
    "402": ("Betadine Ointment", 55),
    "403": ("Cotton Pack", 25)
}

def display_1():
    print("\nCATEGORY 1")
    print("101 || Paracetamol 500mg || Rs.25")
    print("102 || Combiflam Tablet  || Rs.35")
    print("103 || Crocin Advance    || Rs.28")
    print("104 || Dolo 650          || Rs.30")
    print("105 || Calpol Syrup      || Rs.48")

def display_2():
    print("\nCATEGORY 2")
    print("201 || Azithromycin 500mg || Rs.120")
    print("202 || Amoxicillin 250mg   || Rs.65")
    print("203 || Cefixime 200mg      || Rs.140")

def display_3():
    print("\nCATEGORY 3")
    print("301 || Gelusil Syrup       || Rs.95")
    print("302 || Digene Tablet       || Rs.22")
    print("303 || ORS Packet          || Rs.20")

def display_4():
    print("\nCATEGORY 4")
    print("401 || Bandage Roll        || Rs.30")
    print("402 || Betadine Ointment   || Rs.55")
    print("403 || Cotton Pack         || Rs.25")

def print_menu():
    print("\n------- MENU --------")
    print("1. CATEGORY 1")
    print("2. CATEGORY 2")
    print("3. CATEGORY 3")
    print("4. CATEGORY 4")
    print("5. SHOW BILL")
    print("6. EXIT")

def print_all_categories():
    display_1()
    display_2()
    display_3()
    display_4()


# ---------------- SIMPLE PAYMENT CHECKS ----------------
def payment(total):
    print("\nSelect Payment Method:")
    print("1. Cash")
    print("2. UPI")
    print("3. Debit/Credit Card")

    option = input("Enter your payment option: ")

    if option == "1":
        print("Payment Received in CASH ")

    elif option == "2":
        upi = input("Enter UPI ID: ")
        if "@" in upi:
            print("Payment Successful via UPI ")
        else:
            print(" Invalid UPI ID! Payment Failed.")
            return False

    elif option == "3":
        card = input("Enter 4-digit Card PIN: ")
        if card.isdigit() and len(card) == 4:
            print("Payment Successful via Card ")
        else:
            print(" Invalid Card PIN! Payment Failed.")
            return False

    else:
        print("Invalid payment option.")
        return False

    return True


# ---------------- MAIN PROGRAM ----------------
def main():
    print_menu()
    print_all_categories()

    while True:
        choice = input("\nEnter your choice: ")

        if choice == "1":
            display_1()
        elif choice == "2":
            display_2()
        elif choice == "3":
            display_3()
        elif choice == "4":
            display_4()

        elif choice == "5":
            print("\n------- INVOICE -------")
            total = 0

            for name, qty, price in bill:
                amount = qty * price
                print(f"{name} x {qty} = Rs.{amount}")
                total += amount

            print("-----------------------------")
            print("Total Amount: Rs.", total)

            if payment(total):  # check success / fail
                again = input("\nDo you want to buy anything else? (yes/no): ").lower()
                if again == "yes":
                    print_menu()
                    print_all_categories()
                    continue
                else:
                    print("\nThank you for visiting us ")
                    break
            else:
                print("\nPlease try payment again.")
                continue

        elif choice == "6":
            print("\nThanks for visiting us !!!")
            break

        else:
            print("\nInvalid choice! Try again.")
            print_menu()
            print_all_categories()
            continue

        # Purchase
        code = input("\nEnter the medicine code: ")
        qty = int(input("Enter the quantity: "))

        if code in Medicines:
            name, price = Medicines[code]
            bill.append((name, qty, price))
            print(f"\nYou have chosen {name} - Quantity: {qty}")
        else:
            print("\nInvalid Code!")

        print_menu()
        print_all_categories()


main()
