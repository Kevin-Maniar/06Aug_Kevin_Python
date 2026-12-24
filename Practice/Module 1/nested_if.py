java = int(input("Enter Your Java's Mark:-"))
python = int(input("Enter Your python's Mark:-"))
sql = int(input("Enter Your sql's Mark:-"))
django = int(input("Enter Your django's Mark:-"))

if java>=40 and python>= 40 and sql>=40 and django >=40:


    total_marks = java+python+sql+django

    print("Your Total Score",total_marks)

    avg_score = total_marks/4

    print("Your Average_score",avg_score)

    if avg_score>=90:
        print("Your Grade is A")
    elif avg_score >=70:
        print("Your Grade is B")
    elif avg_score >=50:
        print("Your Grade is C")
    else:
        print("Better Luck Next time!!")
else:
    print("Invalid Value")