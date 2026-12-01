###
# Anonymous function checking whether a number is even
#

# the comparison already gives True or False
is_even = lambda number: number % 2 == 0

for n in [4, 7, 0, -6, 15]:
    print(f'{n} is even: {is_even(n)}')