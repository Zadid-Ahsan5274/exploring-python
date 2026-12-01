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
import time, random, threading

def execute_thread(i):
    print(f"{i} sleeps at {time.strftime('%H:%M:%S')}")
    time.sleep(random.randint(1, 5))
    print(f"{i} stops sleeping at {time.strftime('%H:%M:%S')}")

with ThreadPoolExecutor(max_workers=10) as executor:
    executor.map(execute_thread, range(10))

class CustThread(threading.Thread):
    def __init__(self,name):
        threading.Thread.__init__(self)
        self.name = name
    def run(self):
        getTime(self.name)
        print("Thread ",self.name," Execution ends")

def getTime(name):
    print("Thread {} sleeps at {}".format(name,time.strftime("%H:%M:%S",time.gmtime())))
    random_sleep_time = random.randint(1,5)
    time.sleep(random_sleep_time)

thread1 = CustThread("Thread - 1")
thread2 = CustThread("Thread - 2")

thread1.start()
thread2.start()

print("Thread - 1 alive: ",thread1.is_alive())
print("Thread - 2 alive: ",thread2.is_alive())
print("Thread - 1 name: ",thread1.name)
print("Thread - 2 name: ",thread2.name)
thread1.join()
thread2.join()
print("Execution ends")

class BankAccount(threading.Thread):
    account_balance = 100
    def __init__(self,name,money_request):
        threading.Thread.__init__(self)
        self.name = name
        self.money_request = money_request

    def run(self):
        threadLock.acquire()
        BankAccount.get_money(self)
        threadLock.release()

    @staticmethod
    def get_money(customer):
        print("{} tries to withdraw ${} at {}".format(customer.name, customer.money_request, time.strftime("%H:%M:%S",time.gmtime())))
        if BankAccount.account_balance - customer.money_request > 0:
            BankAccount.account_balance -= customer.money_request
            print("New Account Balance: {}".format(BankAccount.account_balance))
        else:
            print("Not enough money in the account, current balance is {}".format(BankAccount.account_balance))

        time.sleep(3)
threadLock = threading.Lock()
duog = BankAccount("Duog",20)
paul = BankAccount("paul",500)
sally = BankAccount("sally",10)

duog.start()
paul.start()
sally.start()

duog.join()
paul.join()
sally.join()

print("Execution ends")