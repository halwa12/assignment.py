def temperature_converter():
    print("Temperature Converter")
    print("1. Fahrenheit to Celsius")
    print("2. Celsius to Fahrenheit")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        F = float(input("Enter temperature in Fahrenheit: "))
        C = (5/9) * (F - 32)
        print(f"{F}°F = {C:.2f}°C")

    elif choice == "2":
        C = float(input("Enter temperature in Celsius: "))
        F = (9/5) * C + 32
        print(f"{C}°C = {F:.2f}°F")

    else:
        print("Invalid choice!")

# Run the program
temperature_converter()
