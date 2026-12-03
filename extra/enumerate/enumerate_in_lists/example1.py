fruits = ["apple", "banana", "cherry"]

print(list(enumerate(fruits)))
# [(0, 'apple'), (1, 'banana'), (2, 'cherry')]
"""
converted to lists of tuples
"""
print(list(enumerate(fruits,0)))
print(list(enumerate(fruits,-1)))
print(list(enumerate(fruits,-2)))
