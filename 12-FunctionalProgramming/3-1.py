###
# Converts card payments from EUR to PLN with map()
#
transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# map(function, list) - applies the function to every element;
# list() - turns the result of map() into a list
transactions_in_pln = list(map(lambda x: x * 4.5, transactions_in_eur))

# print pln list
for amount in transactions_in_pln:
    print(f'{amount:.2f}')