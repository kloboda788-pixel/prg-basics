###
# Numbers 1-20 divisible by 2 and 3 with filter()
#
numbers = list(range(1, 21))

divisible = list(filter(lambda n: n % 2 == 0 and n % 3 == 0, numbers))

print(divisible)   # [6, 12, 18]