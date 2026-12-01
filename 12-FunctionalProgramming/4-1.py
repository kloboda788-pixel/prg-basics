###
# Displays employees whose surnames start with 'J'
#
employees = ["SMITH Lucy", "JONES Janet", "LEE Jerry",
             "JACKSON Peter", "JOHNSON Rick",
             "LEWIS Terry", "CLARKE Robin"]

# filter(function, list) - keeps only the elements for which the function returns True
# e[0] - the first letter of the text (the surname is written first)
emp_J = list(filter(lambda e: e[0] == "J", employees))

# print a list
for employee in emp_J:
    print(employee)