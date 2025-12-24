# Shop Bill Calculator
  #price of 3 items
p1 = float(input("Enter price of item 1: "))
p2 = float(input("Enter price of item 2: "))
p3 = float(input("Enter price of item 3: "))

total = p1 + p2 + p3

if total > 1000:
    discount = total * 5 / 100
    total_after_discount = total - discount
    print("Total price after 5% discount is:", total_after_discount)