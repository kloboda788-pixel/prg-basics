###
# Calculates the total value of products in stock
#
stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

# every element is a tuple (quantity, price):
# p[0] - quantity, p[1] - unit price
values = map(lambda p: p[0] * p[1], stock)
total = sum(values)

print('Products in stock:', stock)
print(f'Total value: {total:.2f}')