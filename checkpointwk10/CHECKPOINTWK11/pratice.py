# def fizzbuzz_plus(n):
#   if n == 0:
#     return []
#   dic = {
#     3: "Fizz",
#     5: "Buzz",
#     7: "Bazz"
#   }
#   result = ""
#   for keys in dic.keys():
#     if n % keys == 0:
#       result += dic[keys]
#   return result or n
# print(fizzbuzz_plus(35))

# def count_letters(text):
#   vowels = ""
#   consonants = 0
#   for char in text.lower():
#     if "0" <= char <= "9":
#         vowels += char  
#   return (vowels)
# print(count_letters("HELLO, WORLD 123"))
def get_valid_input(prompt):
  while True:
    spelling = input(prompt)
    if spelling.replace(" ", "").isalpha():
      return spelling
    print("Enter correct spelling\n")

def get_valid_number(prompt1):
  while True:
    number = input(prompt1)
    if number.isdigit():
      return int(number)
    print("Enter a valid number\n")

def shopping_cart():
  display = """
WELCOME TO CLEMZY ONLINE MART
  OPTIONS
  1. ADD ITEM
  2. REMOVE ITEM
  3. VEIW CART
  4. CART TOTAL
  5. APPLY DISCOUNT
"""  
  print(display)

  cart = {}

  while True:

    user_input = input("\nEnter Options: ")

    if user_input == "1":
      name = get_valid_input("Enter Goods Name: ").capitalize()
      price = get_valid_number("Enter price: ")
      qty = get_valid_number("Enter qty: ")

      cart[name] = {
        "price": price,
        "qty": qty
      }

    elif user_input == "2":
      remove = input("Type in what you want to remove: ")
      if remove in cart:
        cart.pop(remove)
        print("Item removed successfully")
      else:
        print("There's nothing to removed")

    elif user_input == "3":
      for key, value in cart.items():
        print(key)
        print("Price:", value["price"])
        print("Qty:", value["qty"])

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
      if total <= 20000:
        discount = total * 0.10
      elif total <= 30000:
        discount = total * 0.15
      else:
        discount = total * 0.20
    
      final_total = total - discount  
      print(final_total)
shopping_cart()
