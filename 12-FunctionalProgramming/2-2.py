###
# Sorts names by their length - a lambda as the key of sorted()
#
names = ['James', 'Emily', 'William', 'Olivia', 'Benjamin', 'Sophia', 'Henry']

print('Unsorted list:')
print(names)

# key= - a function applied to every element before comparing;
# here the names are compared by their length
sorted_names = sorted(names, key=lambda name: len(name))
# shorter: sorted(names, key=len)

print('Sorted list:')
for name in sorted_names:
    print(name)