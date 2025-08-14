medical_cause=input("Enter your medical cause: Y for yes / N for no ")
attendence=int(input("Enter your attendence "))
if(medical_cause=="Y"):
    print("You are allowed")
else:
    if(attendence>=75):
        print("You are allowed")
    else:
        print("You are not allowed")

