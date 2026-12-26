"""

1. Write 'railway_fare.py' that asks for the journey distance in km and the travel class (SL, 3A or 2A) and prints the fare using one if-elif-else chain: SL at ₹0.80 per km, 3A at ₹2.10 per km and 2A at ₹3.00 per km. Print an error message for any other class. 

Hint: Convert the distance with `float()` before multiplying. Constraint: Do not use loops.

2.Extend 'railway_fare.py' to ask for the passenger's age and add a nested if inside the SL branch: age 60 or above gets 40 percent off, age below 12 gets 50 percent off, everyone else pays the full fare. 3A and 2A have no concession. Print the base fare, the concession amount and the final fare.

3. Make 'railway_fare.py' reject bad input by printing a clear error message instead of a fare when the distance is zero or negative, the distance is above 3000 km, or the age is below 1 or above 120. Constraint: Use only if/elif/else; do not use try/except.

Finish 'railway_fare.py' so it prints a neat ticket showing class, distance, age, base fare, concession and final fare in ₹. Run it for (SL, 250 km, age 65), (SL, 100 km, age 8), (3A, 400 km, age 35), (2A, -50 km, age 30) and (AC, 200 km, age 40), and paste all five outputs as a comment at the end of the file.
"""

# Task 1
print("""
+--------------------------------------+
|            RAILWAY FARE              |
+--------------------------------------+
""")

travel_distance = int(input("Enter Journey Distance in KM:-"))
if (travel_distance <=0) or(travel_distance >3000):
    print("\nYou violated our travel distance range! please try agin next time")
    print("Make Sure your distance remain in range 1 to 3000")
else:
    travel_class = input("Class (SL,3A or 2A):-").upper()
    age = int(input("Enter Your Age:"))

    if (age <1) or (age>120):
        print("\nInvalid Age number")
        print("Eligible Age group: 1 to 12 | 13 to 59 | 60 to 120")
    else:
        if travel_class == "SL":
            if(age>=60):

                base_fare = 0.80 * float(travel_distance)
                total_fare = base_fare * 40 / 100
                concession = base_fare - total_fare
                print("Base Fare",base_fare)
                print("Concession Fare:",concession)
                print("Final Fare:-",total_fare)

            elif(age<=12):
                base_fare = 0.80 * float(travel_distance)
                total_fare  = base_fare *50 / 100
                concession = base_fare - total_fare
                print("Base Fare",base_fare)
                print("Concession Fare:",concession)
                print("Final Fare:",total_fare)

            else:
                base_fare = 0.80 * float(travel_distance)
                concession = 000
                total_fare = base_fare
                print("Base Fare",base_fare)
                print("Concession Fare:00")
                print("Final Fare:",total_fare)

        elif travel_class == "2A":
            base_fare = 2.10 * float(travel_distance)
            concession = 00
            total_fare = base_fare
            
        elif travel_class == "3A":
            base_fare = 3 * float(travel_distance)
            concession = 00
            total_fare = base_fare
        else:
            print("Invalid Class")

print("""\n
+--------------------------------+
|            TICKET              |
+--------------------------------+
""")
print(f"""
╔══════════════════════════════════════╗
║           RAILWAY FARE               ║
╠══════════════════════════════════════╣
║  CLASS        : {travel_class:<19}   
║  DISTANCE     : {travel_distance:<19}
║  AGE          : {age:<19}            
╠══════════════════════════════════════╣
║  BASE FARE    : {base_fare:<19}      
║  CONCESSION   : {concession:<19}     
╠══════════════════════════════════════╣
║  FINAL FARE   : {total_fare:<19}     
╚══════════════════════════════════════╝
""")


'''
+--------------------------------------+
|            RAILWAY FARE              |
+--------------------------------------+

Enter Journey Distance in KM:-250
Class (SL,3A or 2A):-sl
Enter Your Age:65
Base Fare 200.0
Concession Fare: 120.0
Final Fare:- 80.0


+--------------------------------+
|            TICKET              |
+--------------------------------+


╔══════════════════════════════════════╗
║           RAILWAY FARE               ║
╠══════════════════════════════════════╣
║  CLASS           : SL                ║
║  DISTANCE        : 250               ║
║  AGE             : 65                ║
╠══════════════════════════════════════╣
║  BASE FARE       : 200.0             ║
║  CONCESSION      : 120.0             ║
╠══════════════════════════════════════╣
║  FINAL FARE      : 80.0              ║
╚══════════════════════════════════════╝
'''