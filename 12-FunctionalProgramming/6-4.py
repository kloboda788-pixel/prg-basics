###
# Third power of numbers 1-20 with map()
#
numbers = list(range(1, 21))

cubes = list(map(lambda n: n ** 3, numbers))

print(cubes)