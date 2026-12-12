first_number = int(input("first number: "))
last_number = int(input("last number: "))

numbers = list(range(first_number, last_number+1))

import random

missing_number = random.randint(first_number, last_number)

new_numbers = numbers.copy()
new_numbers.remove(missing_number)

print(new_numbers)


def find_missing_number(numbers,new_numbers):
    first_number = min(numbers)
    last_number = max(numbers)
    
    for number in range(first_number, last_number+1):
        if number not in new_numbers:
            return f"the missing number is {number}"
        
print(find_missing_number(numbers, new_numbers))