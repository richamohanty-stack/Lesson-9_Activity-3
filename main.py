print("Select your ride: ")
print("1 for Bike")
print("2 for Car")

choice=int(input("Enter your choice: "))

if choice==1:
    print("WHat type of bike? ")
    print("1 for Scooty\n")
    print("2 for Scooter\n")
    choice2=int(input("Enter your 2nd choice: "))
    if choice2==1:
        print("You have selected Scooty")
    else:
        print("You have selected Scooter")

elif choice==2:
    print("WHat type of car? ")
    print("1 for Sedan\n")
    print("2 for SUV\n")
    choice2=int(input("Enter your 2nd choice: "))
    if choice2==1:
        print("You have selected Sedan")
    else:
        print("You have selected SUV") 
    
else:
    print("Invalid Input")