###
# Calculates the average speed of a vehicle - with an anonymous function
#
avg_speed = lambda distance, hours, minutes: distance / (hours + minutes / 60)

distance = float(input('Enter distance in km: '))
hours = int(input('Enter number of travel hours: '))
minutes = int(input('Enter number of travel minutes: '))

print(f'Average speed: {avg_speed(distance, hours, minutes):.1f} km/h')