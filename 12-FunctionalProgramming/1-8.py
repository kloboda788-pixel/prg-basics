###
# Anonymous function returning the initials
#

# [0] - the first letter; upper() - in case a name is written in lowercase
initials = lambda name, surname: (name[0] + surname[0]).upper()

print(initials('Kamil', 'Loboda'))     # KL
print(initials('anna', 'nowak'))       # AN