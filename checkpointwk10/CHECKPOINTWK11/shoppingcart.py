
def get_valid_digit(prompt):
  while True:
    number = input(prompt)
    if number.isdigit():
      return int(number)
    print("Enter a number\n")

def get_valid_spelling(prompt2):
  while True:
    spelling = input(prompt2)
    if spelling.replace(" ", "").isalpha():
      return spelling
    print("Enter valid spelling\n")

def shopping_cart():
  display = """Welcome to an online mart. 
  Options
  1. ADD ITEM
  2. REMOVE ITEM
  3. VIEW CART
  4. CART TOTAL
  5. APPLY DISCOUNT"""
  print(display)

  cart = {}

  while True:
    user_input = input("\nEnter Options: ")

    if user_input == "1":
      add_food_type = get_valid_spelling("Enter Name of foodstuff: ").capitalize()
      add_price = get_valid_digit("Enter price: ")
      add_qty = get_valid_digit("Enter qty: ")

      cart[add_food_type] = {
        "price": add_price,
        "qty": add_qty
      }
      print(cart)
    elif user_input == "2":
      remove = input("Enter what you wnat to remove: ").capitalize()
      if remove in cart:
        cart.pop(remove)
        print("Item removed successfully")
      else:
        print("Item not found")

    elif user_input == "3":
      for key, value in cart.items():
        print(key)
        print("price:",  value["price"])
        print("qty:", value["qty"])

    elif user_input == "4":
      total = 0
      for key, value in cart.items():
        subtotal = value["price"] * value["qty"]
        total += subtotal
      print(total)
      

    elif user_input == "5":
      total = 0
      for key, value in cart.items():
        subtotal = value["price"] * value["qty"]
        total += subtotal
      if total <= 10000:
        discount = total * 0.10
      elif total <= 20000:
       discount = total * 0.15
      else:
        discount = total * 0.20
        final_total = total - discount
      print(final_total)
                
shopping_cart()
 