#Electricity Bill Calculator
units = float(input("Enter the number of electricity units consumed: "))

if units > 100:
    bill_amount = units * 3

elif units < 100 and units >= 200:
    bill_amount = units * 5


elif units <= 200:
    bill_amount = units * 7
    print("Total electricity bill amount is:", bill_amount)