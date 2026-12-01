###
# Calculates the mean of grades without the negative grade (2.0)
#
# In the instruction the last value is "2,0" - a typo for 2.0
grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

# keep only positive grades
positive = list(filter(lambda g: g != 2.0, grades))
mean = sum(positive) / len(positive)

print(f'Arithmetic mean for grades <> 2.0 is {mean:.2f}')