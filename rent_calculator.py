## Inputs we need from the user
# Total rent
# Total food ordered 
# Electricity bill
# Charge per unit (electricity)
# No. of persons living in the flat/hostel

## Output
# Total amount you've to pay 

rent = float(input("Enter your hostel/flat rent: "))
food = float(input("Enter the amount of food ordered: "))
electricity = float(input("Enter the amount of electricity spend: "))
charge_per_unit = float(input("Enter the value of charge per unit: "))
person = float(input("No. of persons living: "))
electricity_bill = electricity * charge_per_unit

output = (food + rent + electricity_bill) / person

print("Each person will pay: ", output)

