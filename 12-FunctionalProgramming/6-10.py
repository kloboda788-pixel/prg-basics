###
# Bar chart of temperatures in cities
#
import matplotlib.pyplot as plt

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# items() gives pairs (city, temperature);
# map() takes the first or the second element of every pair
cities = list(map(lambda item: item[0], temperatures.items()))
values = list(map(lambda item: item[1], temperatures.items()))

plt.bar(cities, values)
plt.title('Temperatures recorded in cities')
plt.xlabel('City')
plt.ylabel('Temperature [°C]')
# a horizontal line at 0 makes negative temperatures easy to see
plt.axhline(0, color='black', linewidth=0.8)
plt.show()