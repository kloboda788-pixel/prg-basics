###
# Sum of numbers with reduce() and an anonymous function
#
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# reduce() combines the elements two by two:
# ((((1+2)+3)+4)+5) = 15
result = reduce(lambda x, y: x + y, numbers)
print(result)  # Output: 15