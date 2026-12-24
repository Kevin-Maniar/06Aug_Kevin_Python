"""
1. Write 'kirana_bill.py' that asks for a customer name, an item name, the quantity bought and the price per unit, and prints one line with the customer, item and quantity. 

Store the quantity using `int()` and the price using `float()`. 

Hint: `input()` always returns text, so convert before doing any arithmetic. 

Constraint: Do not use if/else; it is not taught yet.
"""

print("========================================")
customer_name = input("Enter Your Name:-")
item_name = input("Enter Item Name:-")
quantiy = int(input("How many Quantity?:-"))
price_per_unit = float(input("Price Per Unit:-"))
print("========================================")

print("\nAvanue Supermart")
print('----------------------')
print("\tCustomer Details")

print(f"""
Customer name:{customer_name} 
Item Name:{item_name}
Quanity:{quantiy}
Price/Unit:{price_per_unit}""")


"""
2. Extend 'kirana_bill.py' to calculate the item amount 
(quantity times price), GST at a fixed 5 percent, and the final total, 

and print each on its own line, for example 'GST (5%): ₹9.1', joining text and numbers with `str()` and the + sign. Test with 4 units at ₹45.50. Hint: Calculate GST as `amount * 5 / 100`.
"""

item_cost = quantiy * price_per_unit
GST = item_cost * 5 / 100
total_cost =  item_cost - GST

print(f"GST(5%) {GST} total:{total_cost}")

"""
3. Format the bill in 'kirana_bill.py' using escape characters: print your made-up shop name inside double quotes using `\"`, put a blank line between the customer details and the amounts using `\n`, and line up every label and amount using `\t`. 

Constraint: Use only print() with escape characters; do not use f-strings or `format()`.

Solution --> Line 18,19,20
"""

"""
Finish 'kirana_bill.py' by printing the final total again as whole rupees, converted with `int()`. Then run it for 4 units at ₹45.50 and for 2 units at ₹150, and paste both bills as a comment at the end of the file. 

Hint: `int(191.1)` gives 191; it cuts the decimal part and does not round.
"""

print('----------------------')
print("Final Amount",int(total_cost),"₹")


