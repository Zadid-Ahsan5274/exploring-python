'''
import threading,time, random

def execute_thread(i):
    print("{} thread sleeps at {}".format(i, time.strftime("%H:%M:%S",time.gmtime())))
    random_sleep_time = random.randint(1,5)
    time.sleep(random_sleep_time)
    print("{} thread stops sleeping at {}".format(i, time.strftime("%H:%M:%S",time.gmtime())))

threads = []
for i in range(10):
    thread = threading.Thread(target=execute_thread,args=(i,))
    threads.append(thread)
    thread.start()
    print("Active Threads: ",threading.active_count())
    print("Thread Objects: ",threading.enumerate())
'''
from concurrent.futures import ThreadPoolExecutor
import time, random

def execute_thread(i):
    print(f"{i} sleeps at {time.strftime('%H:%M:%S')}")
    time.sleep(random.randint(1, 5))
    print(f"{i} stops sleeping at {time.strftime('%H:%M:%S')}")

with ThreadPoolExecutor(max_workers=10) as executor:
    executor.map(execute_thread, range(10))