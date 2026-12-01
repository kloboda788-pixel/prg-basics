###
# Sum of even numbers with filter(), reduce() and anonymous functions
#
from functools import reduce

numbers = [2, 4, 6, 3, 7, 5]

# 1. filter - keep the even numbers: [2, 4, 6]
even_numbers = list(filter(lambda n: n % 2 == 0, numbers))
# 2. reduce - add them up: (2+4)+6 = 12
total = reduce(lambda x, y: x + y, even_numbers)

print('Numbers:', numbers)
print('Even numbers:', even_numbers)
print('Sum of even numbers:', total)