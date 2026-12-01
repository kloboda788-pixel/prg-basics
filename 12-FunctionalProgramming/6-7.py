###
# Ski jumping: the highest and the lowest score are discarded
#
scores = [(17, 15, 16, 17, 15),
          (16, 18, 19, 17, 19),
          (19, 15, 15, 19, 18),
          (18, 17, 19, 15, 16)]

# sum of all scores minus the highest and minus the lowest one
# (only ONE highest and ONE lowest are removed, even if they repeat)
totals = list(map(lambda s: sum(s) - max(s) - min(s), scores))

print(totals)   # [48, 54, 52, 51]