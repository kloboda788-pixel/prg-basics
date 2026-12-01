###
# A higher-order function: a function that returns another function
#
def min_pts(limit):
    # check() is created inside min_pts and "remembers" the limit
    def check(pts):
        if pts >= limit:
            return True
        return False
    # the function itself is returned, not its result (no brackets!)
    return check

print("=== MIN 50 PTS TO PASS ===")
assess_test = min_pts(50)           # assess_test is now a function
print(f"52 pts -> {assess_test(52)}")
print(f"39 pts -> {assess_test(39)}")

print("=== MIN 60 PTS TO PASS ===")
assess_test = min_pts(60)           # a new function with a different limit
print(f"52 pts -> {assess_test(52)}")
print(f"39 pts -> {assess_test(39)}")