while True:
    print("----------------------------------")
    print("Welcome To The Bill Spliter App!")
    print("----------------------------------")

    total_bill = float(input("Enter total bill amount:"))
    people = int(input("Enter number of people: "))

    tip_choice = input("Do you want to add tip? (yes/no): ")
 
    tip_amount = 0

    if tip_choice == "yes":
       tip_percent = float(input("Enter tip percentage: "))
       tip_amount = (total_bill * tip_percent) / 100

    final_bill = total_bill + tip_amount
    per_person = final_bill / people

    print("------ Bill Summary ------")
    print("Original Bill :",total_bill)
    print("Tip Amount    :",tip_amount)
    print("Final Bill    :", final_bill)
    print("Each Person Pays :",per_person)
 
    again=input("\n Do another calculations? (yes/no): ")

    if again!="yes":

       print("---thankyou for useing to the our bill spliter app---")
       
       print()

