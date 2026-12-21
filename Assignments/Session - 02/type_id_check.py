"""
4.	Write 'type_id_check.py' that stores a fee (int), a rate (float), a gym name (str), an open flag (bool), a list of 3 workouts and a dictionary with a trainer's name and age, then prints the `type()` of each with a label. Then set `fee_copy = fee`, print `id(fee)` and `id(fee_copy)`, change `fee_copy` to a new value and print both ids again.
"""

fee = 1500
rate = 4.4
gym_name = "Pump Gym"
Open = True
workouts = ["Yoga","Running","Push-Up"]
details = {"Name":"Kevin",'age':24}


print("type of fee is                   |",type(fee))
print("type of rate                     |",type(rate))
print('type of gym_name                 |',type(gym_name))
print('type of open                     |',type(Open))
print('type of workouts                 |',type(workouts))
print('type of details                  |',type(details))
