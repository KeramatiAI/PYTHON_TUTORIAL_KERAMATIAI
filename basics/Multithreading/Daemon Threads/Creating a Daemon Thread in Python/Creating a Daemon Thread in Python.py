"""
Creating a Daemon Thread in Python
To create a daemon thread, you need to set the daemon property to True of the Thread constructor.

t1=threading.Thread(daemon=True)
By default the daemon property is set to None, If you change it to not None, daemon explicitly sets whether the thread is daemonic.

Example
Take a look at the following example to create a daemon thread and check whether the thread daemonic or not using the daemon attribute.
"""
import threading
from time import sleep

# function to be executed in a new thread
def run():
   # get the current thread
   thread = threading.current_thread()
   # is it a daemon thread?
   print(f'Daemon thread: {thread.daemon}')

# Create a new thread and set it as daemon
thread = threading.Thread(target=run, daemon=True)

# start the thread
thread.start()

print('Is Main Thread is Daemon thread:', threading.current_thread().daemon)

# Block for a short time to allow the daemon thread to run
sleep(0.5)
"""
It will produce the following output −

Daemon thread: True
Is Main Thread is Daemon thread: False
"""