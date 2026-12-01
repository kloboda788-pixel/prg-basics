###
# Calculates arithmetic mean of two integer numbers - with a lambda
#

# takes two numbers from keyboard
n1 = int(input('First number: '))
n2 = int(input('Second number: '))

# define an anonymous function:
# lambda parameters: expression - the expression is returned automatically
mean = lambda x, y: (x + y) / 2

# calculates arithmetic mean and print result
result = mean(n1, n2)
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")