###
# Converts speed from m/s to km/h - with a regular function
#

# 1 m/s = 3.6 km/h (3600 s in an hour / 1000 m in a kilometer)
def ms_to_kmh(ms):
    return ms * 3.6

for speed in [10, 35]:
    # :g - prints 36.0 as 36 and hides tiny float errors (126.00000000000001)
    print(f'{speed} m/s = {ms_to_kmh(speed):g} km/h')