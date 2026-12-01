###
# Bar chart of the total number of medals won by each country
#
import matplotlib.pyplot as plt

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}]

# two arrays for the chart, created with map()
countries = list(map(lambda c: c["country"], medals))
totals = list(map(lambda c: c["gold"] + c["silver"] + c["bronze"], medals))

plt.bar(countries, totals)
plt.title('Total number of medals by country')
plt.xlabel('Country')
plt.ylabel('Number of medals')
plt.show()