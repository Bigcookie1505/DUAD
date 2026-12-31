numbers = [7, 2, 3, 4, 5]


def sum_of_numbers(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

result = sum_of_numbers(numbers)
print("The sum of the numbers is:", result)