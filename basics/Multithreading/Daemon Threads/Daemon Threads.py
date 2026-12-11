"""
Daemon threads in Python are useful for running background tasks that are not critical to the program's operation. They allow you to run tasks in the background without worrying about keeping track of them.

Python provides two types of threads: non-daemon and daemon threads. By default, threads are non-daemon threads. This tutorial provides a detailed explanation with relevant examples about daemon threads in Python programming.

Overview of Daemon Threads
Sometimes, it is necessary to execute a task in the background. A special type of thread is used for background tasks, called a daemon thread. In other words, daemon threads execute tasks in the background. These threads handle non-critical tasks that may be useful to the application but do not hamper it if they fail or are canceled mid-operation.

Also, a daemon thread will not have control over when it is terminated. The program will terminate once all non-daemon threads finish, even if there are daemon threads still running at that point of time.

Difference Between Daemon & Non-Daemon Threads
Daemon	Non-daemon
A process will exit if only daemon threads are running (or if no threads are running).	A process will not exit if at least one non-daemon thread is running.
Daemon threads are used for background tasks.	Non-daemon threads are used for critical tasks.
Daemon threads are terminated abruptly.	Non-daemon threads run to completion.
Daemon threads can perform tasks such as −

Create a file that stores Log information in the background.

Perform web scraping in the background.

Save the data automatically into a database in the background.
"""