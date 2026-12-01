###
# Employees: surname in capital letters, comma, first name - with map()
#
employees = [("Smith", "Lucy"), ("Jones", "Janet"), ("Lee", "Jerry"),
             ("Jackson", "Peter"), ("Johnson", "Rick"),
             ("Lewis", "Terry"), ("Clarke", "Robin")]

# every element is a tuple (surname, first name)
formatted = list(map(lambda e: f'{e[0].upper()}, {e[1]}', employees))

for employee in formatted:
    print(employee)