
# ==========================================
# PROJECT 1: INTERACTIVE CALCULATOR
# AND UNIT CONVERTER
# ==========================================

# Conversion factors stored in a dictionary
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# 1. Read valid numeric input
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number, such as 12 or 3.5.")


# 2. Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# 3. Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# 4. Unit converter menu
def unit_converter():
    while True:
        print("\n========== UNIT CONVERTER ==========")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            km = read_number("Enter distance in kilometres: ")
            result = km_to_miles(km)
            print("Distance in miles:", round(result, 2))

        elif choice == "2":
            celsius = read_number("Enter temperature in Celsius: ")
            result = celsius_to_fahrenheit(celsius)
            print("Temperature in Fahrenheit:", round(result, 2))

        elif choice == "3":
            kg = read_number("Enter weight in kilograms: ")
            result = kg_to_pounds(kg)
            print("Weight in pounds:", round(result, 2))

        elif choice == "4":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice! Please select from 1 to 4.")


# 5. Main calculator menu
def main():
    while True:
        print("\n========================================")
        print("       INTERACTIVE CALCULATOR")
        print("========================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Convert Units")
        print("6. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "6":
            print("\nGoodbye! Thank you for using the calculator.")
            break

        elif choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Addition Result:", add(a, b))

            elif choice == "2":
                print("Subtraction Result:", subtract(a, b))

            elif choice == "3":
                print("Multiplication Result:", multiply(a, b))

            elif choice == "4":
                print("Division Result:", divide(a, b))

        elif choice == "5":
            unit_converter()

        else:
            print("Invalid choice! Please select a number from 1 to 6.")


# 6. Execute the program
if __name__ == "__main__":
    main()
