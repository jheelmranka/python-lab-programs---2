# using map() - square root of numbers
# program to find square roots of numbers using map()

import math

numbers = [4, 9, 25, 64, 81]

square_root = list(map(lambda x:math.sqrt(x),numbers))

print("Original List:", numbers)
print("Square Roots:", square_root)
