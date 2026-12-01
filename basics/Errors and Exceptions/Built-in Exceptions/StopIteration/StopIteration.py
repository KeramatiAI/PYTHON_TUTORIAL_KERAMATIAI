# StopIteration
# This error appears when next() function is called after iterator stream exhausts.

it=iter([1,2,3])
next(it)
next(it)
next(it)
next(it)
# Traceback (most recent call last):
#
#    next(it)
# StopIteration
