import threading
import time

start = time.perf_counter()


def do_something():
    print("sleeping 1 sec")
    time.sleep(1)
    print("done sleeping")


#
# do_something()
# do_something()
# instead of just call this funtion 2 times we are now going to create 2 threadings

t1 = threading.Thread(target=do_something)
t2 = threading.Thread(
    target=do_something
)  # in target dont give the funtion () that will call the funtion

t1.start()
t2.start()


finish = time.perf_counter()

print(f"finished in {round(finish - start, 2)} second")
