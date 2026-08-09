item = "wireless mouse"
quantity = 20
unit_price = 112.10
total_amount = quantity * unit_price
is_discontinued = False
discount_amount = round(total_amount * 0.1,2)
final_amount = total_amount - discount_amount

print("item:", item)
print("quantity:", quantity)
print("unit price:", unit_price)
print("Total Amount", total_amount)
print("Is Discontinued:", is_discontinued)
print("Discount Amount:", discount_amount)
print("Final Amount:", final_amount)