import math

base = float(input("Enter base(cm): "))
perpendicular = float(input("Enter perpendicular(cm)"))

hypotanious = math.sqrt(pow(base, 2) + pow(perpendicular, 2))

print(f"The hypotanious is: {round(hypotanious, 2)}")