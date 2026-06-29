from art import text2art

# Dictionary for the Product Menu
productMenu = {
    1: {"name": "Aloha", "price": 13.95},
    2: {"name": "Pepperoni", "price": 13.95},
    3: {"name": "New York Deli", "price": 16.95},
    4: {"name": "Butcher", "price": 16.95},
    5: {"name": "Chicken Nuggets", "price": 9.95},
    6: {"name": "Potato Wedges", "price": 4.95},
    7: {"name": "Garlic Bread", "price": 5.95},
    8: {"name": "Coke 1.5L", "price": 4.95},
    9: {"name": "Jasmine Tea Can", "price": 3.25},
    10: {"name": "Jalapeno Ranch Dip", "price": 0.90}
}


# Cart Storage
cart_items = []


# Display Menu
def display_menu():
    company_name = text2art("SARPINO'S")
    print(company_name)
    print("========================================")
    print("         SARPINOS POINT OF SALE         ")
    print("========================================")
    print("""
\nAvailable Products:
----------------------------------------
1.  Aloha                       $13.95
2.  Pepperoni                   $13.95
3.  New York Deli               $16.95
4.  Butcher                     $16.95
5.  Chicken Nuggets             $9.95
6.  Potato Wedges               $4.95
7.  Garlic Bread                $5.95
8.  Coke 1.5L                   $4.95
9.  Jasmine Tea Can             $3.25
10. Jalapeno Ranch Dip          $0.90
----------------------------------------
""")


# Add to Cart
def add_to_cart():
    user_subtotal = 0
    user_total = 0
    user_add = True #Variable to control the loop if the user wants to pick more products or not

    while user_add == True:
        try:
            user_product_code = int(input("Enter product code: "))
        except ValueError:
            print("Invalid input. Please enter a valid product code.")
            continue

        # Validate the Product Code
        if user_product_code not in productMenu:
            print("Invalid product code.")
            continue
        

        try:
            user_quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Invalid input. Please enter a valid quantity.")
            continue

        # Validate the Quantity
        if user_quantity <= 0:
            print("Quantity must be greater than zero.")
            continue
        

        # Access the Product Menu dictionary
        user_item = productMenu.get(user_product_code)
        print(f"{user_item['name']} added to cart.")
        

        user_subtotal = user_item["price"] * user_quantity #Calculation for the product and quantity
        user_total += user_subtotal #Stores the total for each product to be used later for the final total
        
        # Store Items in Cart
        cart_items.append({
            "name": user_item["name"],
            "price": user_item["price"],
            "quantity": user_quantity,
            "total": user_subtotal
        })


        user_add = input("Add another item? (yes/no): ").lower() #Controls the loop, if yes it continues, if no it ends. Add the .lower in case the user does not type "yes" or "no" in all lowercase letters
        if user_add == "yes":
            user_add = True
        else:
            user_add = False

    return user_total


# Calculate Total
def calculate_total(user_total):
    user_discount = 0
    student_discount = 0.10 # 10% discount for students
    gst_rate = 0.09 # 9% GST

    original_subtotal = user_total # Store the original subtotal before any discounts
    discounted_total = original_subtotal # Copy of original subtotal to apply discount if applicable

    student = input("\nAre you a student? (yes/no): ").lower() #Asks the user if they are a student and stores the answer in a variable
    
    if student == "yes":
        user_discount = original_subtotal * student_discount #Calculate the discount amount
        discounted_total = original_subtotal - user_discount #Apply the discount to the subtotal

    
    # GST Computation
    gst = discounted_total * gst_rate

    grand_total = discounted_total + gst

    return user_total, user_discount, gst, original_subtotal, grand_total


# Print Receipt
def print_receipt(user_total, user_discount, gst, original_subtotal, grand_total):

    print("\n========================================")
    print("                 RECEIPT                ")
    print("========================================")

    # Item List 
    for item in cart_items:
        print(f"{item['name']}   ${item['price']:.2f} x {item['quantity']} = ${item['total']:.2f}")

    print("----------------------------------------")
    print(f"SUBTOTAL:                  ${original_subtotal:.2f}")
    print(f"STUDENT DISCOUNT:         -${user_discount:.2f}")
    print(f"AMOUNT AFTER DISC:         ${original_subtotal - user_discount:.2f}")
    print(f"GST (9%):                 +${gst:.2f}")
    print("----------------------------------------")
    print(f"GRAND TOTAL:               ${grand_total:.2f}")
    print("----------------------------------------")
    
    # Payment Process
    while True:
        try:
            user_payment = float(input("Enter cash amount: $"))
            if user_payment >= grand_total:
                break
            print("Insufficient payment. Try again.")
        except ValueError:
            print("Please enter a valid amount.")

    user_change = user_payment - grand_total
    print("----------------------------------------")
    print(f"CASH:                      ${user_payment:.2f}")
    print(f"CHANGE:                    ${user_change:.2f}")
    print("----------------------------------------")
    print("Thank you for your purchase!")


# Main Program
display_menu()

user_total = add_to_cart()

user_total, user_discount, gst, original_subtotal, grand_total = calculate_total(user_total)

print_receipt(user_total, user_discount, gst, original_subtotal, grand_total)