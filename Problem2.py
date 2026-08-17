def first_missing_value(numbers):

    n=len(numbers)
    total=(n+1)*(n+2)//2

    for number in numbers:

        total -= int(number)

    return total

numbers=input()

print(first_missing_value(numbers))