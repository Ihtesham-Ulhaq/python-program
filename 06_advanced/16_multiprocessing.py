# multiprocessing = running tasks in parallel on multiple CPU cores
#                   bypassing the Global Interpreter Lock
#                   better for CPU-bound tasks
#                   uses processes instead of threads
#                   higher memory consumption
#                   inter-process communication is more complex
#                   slower to start
#                   built-in 'multiprocessing' module
#                   multiprocessing = better for CPU-bound tasks
#                   threading = better for I/O-bound tasks


from multiprocessing import Process, cpu_count
import time


def counter(num):
    count = 0
    while count < num:
        count += 1


def main():
    starting_time = time.perf_counter()

    print(f"cpu count: {cpu_count()}")

    a = Process(target=counter, args=(125000000,))  # (arguments must be in tuple)
    b = Process(target=counter, args=(125000000,))
    c = Process(target=counter, args=(125000000,))
    d = Process(target=counter, args=(125000000,))
    e = Process(target=counter, args=(125000000,))
    f = Process(target=counter, args=(125000000,))
    g = Process(target=counter, args=(125000000,))
    h = Process(target=counter, args=(125000000,))

    a.start()
    b.start()
    c.start()
    d.start()
    e.start()
    f.start()
    g.start()
    h.start()

    a.join()  # wait until process is finished
    b.join()
    c.join()
    d.join()
    e.join()
    f.join()
    g.join()
    h.join()

    ending_time = time.perf_counter()
    elasped_time = ending_time - starting_time

    print(f"finished in: {elasped_time} seconds")


if __name__ == "__main__":
    main()
