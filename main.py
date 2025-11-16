print("=== Unit Converter Tool ===")
print("1. Meters to Centimeters")
print("2. Kilograms to Grams")
print("3. Celsius to Fahrenheit")

choice = input("Enter choice (1-3): ")

if choice == "1":
    m = float(input("Enter meters: "))
    result = m * 100
    print(f"\nConversion: Meters → Centimeters")
    print(f"Input: {m} m")
    print(f"Result: {result:.2f} cm")

elif choice == "2":
    kg = float(input("Enter kilograms: "))
    result = kg * 1000
    print(f"\nConversion: Kilograms → Grams")
    print(f"Input: {kg} kg")
    print(f"Result: {result:.2f} g")

elif choice == "3":
    c = float(input("Enter Celsius: "))
    result = (c * 9/5) + 32
    print(f"\nConversion: Celsius → Fahrenheit")
    print(f"Input: {c} °C")
    print(f"Result: {result:.2f} °F")

else:
    print("Invalid choice!")
