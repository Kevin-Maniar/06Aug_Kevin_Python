"""
1.	Write 'gym_member.py' that creates at least 6 variables for one fictional gym member, including a str, an int, a float and a bool value (for example name, age, monthly_fee, plan_months, city, is_active), and prints each as a label followed by its value. Constraint: Assign all values in the code; do not use `input()`.
"""

name = "Shubman Gill"
age = 25
monthly_fee = 1200
plan_months = 6
city = 'Mumbai'
is_active = True

print("Name:", name)
print("Age:", age)
print("Monthly Fee:", monthly_fee)
print("plan_months", plan_months)
print("City:-", city)
print("Membership Active:-", is_active)

'''
2.	Extend 'gym_member.py' to calculate `total_fee` (monthly fee times plan months), add a one-time `registration_fee` of ₹500, and store the result in `amount_payable`, then print all three. Use a monthly fee of ₹1200 and a 6-month plan, so the amount payable is ₹7700. Hint: Write numbers without commas in code, for example 1200.
'''


otr = 500
total_fee = (monthly_fee * plan_months) + (otr)
amount_payable = total_fee

print(f"Monthly fee {monthly_fee}₹, Service plan {plan_months}M, Payable amount is {amount_payable}₹")



