###
# Students with results between 50 and 70 points
#
test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}]

# every element is a dictionary; 50 <= x <= 70 - a chained comparison
selected = list(filter(lambda s: 50 <= s["result"] <= 70, test_results))

for student in selected:
    print(f'{student["name"]}: {student["result"]} pts')