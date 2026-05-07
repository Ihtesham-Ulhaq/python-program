# daemon threading = a thread that runs in the background,
#                     not important for the program to run.
#                     your program will not wait for daemon threads to complete before exiting.
#                     non-daemon threads cannot normally be terminated
#                     however, daemon threads are abruptly stopped at shutdown.
#                     thus, daemon threads should not be used for tasks that
#                     perform critical operations or data corruption may occur.
#                     useful for background tasks that run continuously,
#                     such as monitoring, logging, garbage collection, waiting for user input, etc.

import threading
import time


def timer():
    count = 0
    while True:
        time.sleep(1)
        count += 1
        print(f"Logged in for {count} seconds")


x = threading.Thread(target=timer, daemon=True)
x.start()

answer = input("do you want to exit? (y/n): ")
print("exiting program...")
