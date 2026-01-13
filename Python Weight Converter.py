# Python Weight Converter
weight = float(input("Enter weight: "))
unit = input("Is the weight in (K)g or (L)bs? ").strip().upper()
if unit == 'K':
    converted = weight * 2.20462
    print(f"{weight} kg is {converted:.2f} lbs")
elif unit == 'L':
    converted = weight / 2.20462
    print(f"{weight} lbs is {converted:.2f} kg")
else:
    print("Invalid unit. Please enter 'K' for kilograms or 'L' for pounds.")
# This program converts weight between kilograms and pounds based on user input.