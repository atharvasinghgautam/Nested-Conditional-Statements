print("Select your ride")
print("1.car")
print("2.bike")
choice=int(input("Enter your choice "))
if(choice==1):
    print("What type of car ?")
    print("1.Rolls Royce")
    print("2.Konisegg")
    choice2=int(input("Enter your choice "))
    if(choice2==1):
        print("You sellected Rolls Royce ")
    else:
        print("You selected Konisegg")
elif(choice==2):
    print("What type of bike ?")
    print("1.Yamaha")
    print("2.Hayabusa")
    choice3=int(input("Enter your choice "))
    if(choice3==1):
        print("You sellected Yamaha ")
    else:
        print("You selected Hayabusa")
else:
    print("Invalid choice")