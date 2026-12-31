print("New assignment")


def show_menu():
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Clear result")


def get_number(message):
    try:
        return float(input(message))

    except ValueError:
        print("Invalid number. Please try again.")
        return None


def add(current_number, number):
    return current_number + number


def subtract(current_number, number):
    return current_number - number


def multiply(current_number, number):
    return current_number * number


def divide(current_number, number):
    return current_number / number


def calculate(current_number, option):
    try:
        if option == "1":
            number = get_number("Enter a number to add: ")

            if number is not None:
                current_number = add(current_number, number)
                print("Result:", current_number)

        elif option == "2":
            number = get_number("Enter a number to subtract: ")

            if number is not None:
                current_number = subtract(current_number, number)
                print("Result:", current_number)

        elif option == "3":
            number = get_number("Enter a number to multiply: ")

            if number is not None:
                current_number = multiply(current_number, number)
                print("Result:", current_number)

        elif option == "4":
            number = get_number("Enter a number to divide: ")

            if number is not None:
                current_number = divide(current_number, number)
                print("Result:", current_number)

        elif option == "5":
            current_number = 0
            print("Result cleared.")

        else:
            print("Invalid option. Please try again.")

    except ZeroDivisionError:
        print("You cannot divide by zero.")

    return current_number


def main():
    print("New assignment")

    current_number = 0

    while True:
        print("Current number is:", current_number)

        show_menu()

        option = input("Choose an option: ").strip()

        current_number = calculate(current_number, option)


main()
