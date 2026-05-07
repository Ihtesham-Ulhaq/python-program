
# thread = flow of execution. like a separate order of instructions.
#          however, each thread takes a turn running to achieve concurrency (doing multiple things at once).
#          GIL = global interpreter lock,
#          allows only one thread to hold the control of the Python interpreter at any one time.

# cpu bound = program/task that spends most of its time waiting for internal events (cpu intensive)
#             use multiprocessing module
#             i.e. video encoding, 3d rendering, scientific computations
# io bound  = program/task that spends most of its time waiting for external events (file system, network, user input)
#             use threading module
#             i.e. web scraping, network operations, file operations


import threading
import time


def eat_braekfast():
    time.sleep(3)
    print("eating breakfast")


def drink_coffee():
    time.sleep(4)
    print("drinking coffee")


def study():
    time.sleep(5)
    print("studying python")


x = threading.Thread(target=eat_braekfast, args=())
x.start()
y = threading.Thread(target=drink_coffee, args=())
y.start()
z = threading.Thread(target=study, args=())
z.start()
x.join()
y.join()
z.join()

# eat_braekfast()
# drink_coffee()
# study()
print(threading.active_count())  # number of active threads
print(threading.enumerate())     # list of all active threads
