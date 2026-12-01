###
# Percentage of incorrectly filled bottles
#
capacity = 500          # ml
tolerance = 2           # %
filled = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

# higher-order function: returns a function checking the tolerance
# 2% of 500 ml = 10 ml, so the correct range is 490-510 ml
def incorrect(capacity, tolerance):
    max_difference = capacity * tolerance / 100
    return lambda ml: abs(ml - capacity) > max_difference

wrong = list(filter(incorrect(capacity, tolerance), filled))
percent = len(wrong) / len(filled) * 100

print(f'Bottle capacity:    {capacity}ml')
print(f'Filling tolerance:  {tolerance}%')
print(f'Filled bottles:     {",".join(map(str, filled))}')
print(f'Incorrectly filled: {percent:.0f}%')