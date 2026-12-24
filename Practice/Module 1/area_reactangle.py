print("""
|----------------------------------------|
| Press 1 to calculate area of circle    |
| Press 2 to calculate area of reactnagle|
|----------------------------------------|
""")

choice = int(input("Enter Your Choice:-"))

if(choice == 1):
    pie = 3.14
    r = int(input("Enter Value of Radius:-"))

    area_of_circle = pie*r*r
    print("Area of Circle is:-",area_of_circle)

elif(choice == 2):

    l = int(input("Enter Length of Rectangle"))
    w = int(input("Enter Width of Rectangle"))

    area_of_rectangle = l*w
    print("Area of Rectangle is:-",area_of_rectangle)

else:
    print("Invalid CHoice!!")