"""
The acquire() Method
The acquire() method of the Lock class changes the lock's state from unlocked to locked. It returns immediately unless the optional blocking argument is set to True, in which case it waits until the lock is acquired.

Here is the Syntax of this method −

Lock.acquire(blocking, timeout)
Where,

blocking − If set to False, it means do not block. If a call with blocking set to True would block, return False immediately; otherwise, set the lock to locked and return True.

timeout − Specifies a timeout period for acquiring the lock.

The return value of this method is True if the lock is acquired successfully; False if not.
"""