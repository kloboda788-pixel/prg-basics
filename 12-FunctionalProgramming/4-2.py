###
# Displays speed values higher than the allowed speed
#
speeds = [48, 47, 54, 50, 42, 68, 39, 46]
max_speed = 50

# 50 km/h is still allowed, so the condition is "> 50"
too_fast = list(filter(lambda s: s > max_speed, speeds))

# map(str, ...) changes numbers into texts, so join() can glue them with commas
print('Recorded values:', ','.join(map(str, speeds)))
print('Speed too high:', ','.join(map(str, too_fast)))