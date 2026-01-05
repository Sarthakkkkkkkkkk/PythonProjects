# ##Inputs needed from the user
# Total rent
#Total food cost
# Electricity units spend
# charge per unit
#No of persons living

# ##output
# Total amount you have to pay is

rent=int(input("Enter your hostel rent: "))
food=int(input("Enter the amount of food ordered: "))
electricity_spend=int(input("Enter the total of electricity spend: "))
charge_per_unit=int(input("Enter the charge per unit on electricity: "))
persons=int(input("Enter the persons living in the rent: "))

total_bill=electricity_spend*charge_per_unit
total_rent=(rent+food+total_bill)//persons
print("Each person will pay: ",total_rent)