
print("REAL ESTATE PROPERTY PURCHASE CALCULATOR")

customer_name = input("Enter Customer Name: ")
property_id = input("Enter Property ID: ")

property_area = float(input("Enter Property Area in Square Feet: "))
price_per_sqft = float(input("Enter Price Per Square Foot: "))

registration_percentage = float(input("Enter Registration Charges Percentage: "))
stamp_percentage = float(input("Enter Stamp Duty Percentage: "))

interior_cost = float(input("Enter Interior Design Cost: "))
discount_percentage = float(input("Enter Discount Percentage: "))

base_price = property_area * price_per_sqft

discount_amount = base_price * discount_percentage / 100

final_property_price = base_price - discount_amount

registration_charges = final_property_price * registration_percentage / 100

stamp_duty = final_property_price * stamp_percentage / 100

total_purchase_cost = final_property_price + registration_charges + stamp_duty + interior_cost

average_cost = total_purchase_cost / property_area

print("\n========== PROPERTY PURCHASE QUOTATION ==========")

print(f"Customer Name: {customer_name}")
print(f"Property ID: {property_id}")
print(f"Property Area: {property_area} Sq. Ft.")
print(f"Price Per Square Foot: Rs. {price_per_sqft:.2f}")

print("-----------------------------------------------")

print(f"Base Property Price: Rs. {base_price:.2f}")
print(f"Discount Amount: Rs. {discount_amount:.2f}")
print(f"Final Property Price: Rs. {final_property_price:.2f}")
print(f"Registration Charges: Rs. {registration_charges:.2f}")
print(f"Stamp Duty: Rs. {stamp_duty:.2f}")
print(f"Interior Design Cost: Rs. {interior_cost:.2f}")

print("-----------------------------------------------")

print(f"Total Purchase Cost: Rs. {total_purchase_cost:.2f}")
print(f"Average Cost Per Square Foot: Rs. {average_cost:.2f}")

print("================================================")
print("Thank You!")
