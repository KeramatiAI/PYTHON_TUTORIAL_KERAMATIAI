"""Checking Variable Type at Runtime
To check the type of a variable at runtime while using pdb, you can use the whatis command at the pdb prompt. The example below demonstrates how to use the whatis command −
"""
import pdb

a = 10
b = 20.5
c = "Hello, World!"

pdb.set_trace()  # Set a breakpoint here
"""The output of the program will be −

> /tmp/ipython-input-1057349253.py(7)<cell line: 0>()
      3 a = 10
      4 b = 20.5
      5 c = "Hello, World!"
      6 
----> 7 pdb.set_trace()  # Set a breakpoint here

ipdb> whatis a
<class 'int'>
ipdb> whatis b
<class 'float'>
ipdb> whatis c
<class 'str'>"""