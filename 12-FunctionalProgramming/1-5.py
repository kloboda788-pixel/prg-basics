###
# Calculates the average speed of a vehicle - with a regular function
#

# minutes are changed into hours: 23 min = 23/60 h
def avg_speed(distance, hours, minutes):
    return distance / (hours + minutes / 60)

distance = float(input('Enter distance in km: '))
hours = int(input('Enter number of travel hours: '))
minutes = int(input('Enter number of travel minutes: '))

# :.1f - one decimal place
print(f'Average speed: {avg_speed(distance, hours, minutes):.1f} km/h')