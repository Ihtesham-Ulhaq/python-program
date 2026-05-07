# MultiThreading = Used to perform multiple tasks concurrently (Multitasking)
#                  Good for I/O bound tasks like reading files or fetching
#                  data from APIs
#                  threading.Thread(target=my_function)


import threading
import time


def walk_dog(name):
    time.sleep(8)
    print(f"You finish walking {name}")


def take_out_trash():
    time.sleep(2)
    print("You take out the trash")


def get_mail(first, last):
    time.sleep(4)
    print(f"You get a mail from {first} {last}")


# will do these task one by one on single thread so
# it will take about 14 sec to do all.
""" walk_dog()
take_out_trash()
get_mail() """


chore1 = threading.Thread(target=walk_dog, args=("Scooby",))
# args to add any arugument which function needs
# while args are a tuple for threading so when we add a single argument we need
# to still add a (,) to let python know its a tuple not
# a single string enclosed in small brackets and it shows
# error without , bcz string cant be in bracket
# small bracket are used for tuple
chore1.start()


chore2 = threading.Thread(target=take_out_trash)
chore2.start()


chore3 = threading.Thread(target=get_mail, args=("John", "Dio"))
chore3.start()


chore1.join()
chore2.join()
chore3.join()

# thread.join() method will wait for all threadding task to be
# completely executed before moving to next program which doesnt have time like
# print statement which doesnt have a time delay to delay its execution

print("All chores are complete!")
