###
# Cities with positive temperatures - filter() on a dictionary
#
temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# a loop (and filter) over a dictionary goes over its keys - the city names;
# temperatures[city] reads the temperature of that city
positive = list(filter(lambda city: temperatures[city] > 0, temperatures))

print('Cities with positive temperatures:', ' '.join(positive))