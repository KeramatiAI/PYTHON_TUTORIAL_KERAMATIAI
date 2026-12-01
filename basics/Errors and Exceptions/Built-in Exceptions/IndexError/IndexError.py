"""IndexError
It is shown when trying to access item at invalid index."""

numbers=[10,20,30,40]

for n in range(5):
   print (numbers[n])

# It will produce the following output −
#
# 10
# 20
# 30
# 40
# Traceback (most recent call last):
#
#    print (numbers[n])
# IndexError: list index out of range

"""
Solution:
len(numbers)

Replace:

for n in range(len(numbers)):
   print (numbers[n])
"""

for n in range(len(numbers)):
   print (numbers[n])
