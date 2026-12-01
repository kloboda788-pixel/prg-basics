###
# Calculates arithmetic mean of two integer numbers
#
def mean(x, y):
    return (x + y) / 2

# takes two numbers from keyboard
# int() - input() always returns text
n1 = int(input('First number: '))
n2 = int(input('Second number: '))

# calculates arithmetic mean and print result
result = mean(n1, n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')