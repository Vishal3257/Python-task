# mobile recharge calculator

amount = float(input("Enter the recharge amount: "))

if amount >= 199:
    extra = amount * 10 / 100
    final_amount = amount - extra
    print("Total recharge amount after 10% discount is:", final_amount)
else:
    print("No discount applied. Total recharge amount is:", amount)