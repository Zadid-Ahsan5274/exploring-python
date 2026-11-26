def mul_by_2(num):
    return num*2

times_2 = mul_by_2
print("5 * 2 = ",times_2(5))

def do_math(func,num):
    return func(num)
print("8 * 2 = ",do_math(mul_by_2,8))

def get_func_mul_by_num(num):
    def mult_by(value):
        return num * value
    return mult_by

generated_function = get_func_mul_by_num(5)
print("5 * 10 = ",generated_function(10))

list_of_functions = [times_2,generated_function]
print("5 * 9 = ",list_of_functions[1](9))

odds_list = []
def is_odd(num):
    return num % 2 != 0

def func(num_list,is_odd):
        for i in range (len(num_list)):
            if is_odd(num_list[i]):
                odds_list.append(num_list[i])
        return odds_list

print(func(range(1,30), is_odd))

def random_function(name:str,age:int,weight:float)->str:
    print("Name : {}".format(name))
    print("Age : {}".format(age))
    print("Weight : {}".format(weight))
    return "{} is {} years old and weighs {} kg".format(name,age,weight)

print(random_function("Derek",41,165.5))
print(random_function(89, "Derek","Turtle"))
print(random_function.__annotations__)

# lambda functions
sum = lambda num1,num2:num1+num2
print("Sum:",sum(4,5))
can_vote = lambda age: True if age >= 18 else False
print("Can vote:",can_vote(16))
power_list = [lambda x:x**2,lambda x:x**3,lambda x:x**4]

for function in power_list:
    print(function(4))

attack = {"quick":(lambda:print("Quick Attack")),
"power":(lambda:print("Power Attack")),
"missed":(lambda : print("Missed Attack"))
}
attack['quick']()
import random
attack_key = random.choice(list(attack.keys()))
attack[attack_key]()

flipList = []

for i in range(1,1000):
    flipList = flipList + list(random.choice(['H','T']))
print("H: ",flipList.count('H'))
print("T: ",flipList.count('T'))

oneTo10 = range(1,11)
def dbl_number(num):
    return num*2
print(list(map(dbl_number,oneTo10)))
print(list(map(lambda x:x*3,oneTo10)))
aList = list(map((lambda x,y:x+y),[1,2,3],[1,2,3]))
print(aList)
print(list(filter(lambda x: x% 2 !=0,range(1,20))))

random_list = list(random.randint(1,1001) for i in range(100))
print(list(filter(lambda x: x%9 == 0,random_list)))

from functools import reduce
print(reduce((lambda x,y:x+y),range(50,66)))











