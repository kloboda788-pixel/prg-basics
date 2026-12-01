###
# Test results above different pass limits - filter() + a higher-order function
#
results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

# returns a function that checks the given limit
def min_pts(limit):
    return lambda pts: pts >= limit

for limit in [70, 40, 30]:
    # min_pts(limit) creates the checking function for this limit
    passed = list(filter(min_pts(limit), results))
    print(f'Min {limit} pts: {passed}')