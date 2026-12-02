amount = 55
pen_cost = 7
each_pen = amount//pen_cost
print(f"Each Pen Cost is {each_pen}." )

pen_remainder = amount % pen_cost
print(f"Remaining Amount is {pen_remainder}.")

pencil_cost = 2
print(f"Pencils bought are {pen_remainder // pencil_cost}.")

total_balance = pen_remainder % pencil_cost
print(f"Total Remaining Balance is {total_balance}.")