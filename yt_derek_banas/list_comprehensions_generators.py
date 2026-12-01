'''
sample_str = iter("This is a sample string")
print("Char: ",next(sample_str))
print("Char: ",next(sample_str))
print("Char: ",next(sample_str))
print("Char: ",next(sample_str))
print("Char: ",next(sample_str))
print("Char: ",next(sample_str))
print("Char: ",next(sample_str))

class Alphabet:
    def __init__(self):
        self.letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.index = -1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.letters) - 1:
            raise StopIteration
        self.index +=1
        return self.letters[self.index]

alpha = Alphabet()
for letter in alpha:
    print(letter, end=" ")
print()
'''

derek = {"fName":"Derek","lName":"Banas"}

for key in derek:
    print("{} : {}".format(key, derek[key]))

class FibonacciGenerator:
    def __init__(self):
        self.first = 0
        self.second = 1

    def __iter__(self):
        return self

    def __next__(self):
        fibNum = self.first + self.second
        self.first = self.second
        self.second = fibNum
        return fibNum

fibonacciSequence = FibonacciGenerator()
for i in range(10):
    print(next(fibonacciSequence),end=" ")
print()

print(list(map(lambda x: x * 2, range(1,11))))
print([2 * x for x in range(2,40)])
print(list(filter(lambda x : x % 2 != 0, range(1,30))))
print([x for x in range(1,25) if x % 2 == 0])

# Generate 50 values
# Take to the power of 2
# Return multiples of 8

print([x ** 2 for x in range(50) if x % 8 == 0])
print([x * y for x in range(1,3) for y in range(11,16)])

# Generate a list of 10 values
# Multiply them by 2
# Return multiples of 8
print([x for x in (i*2 for i in range(10))if x % 8 == 0])

import random
print([x for x in [random.randint(1,1001) for i in range(50)] if x % 9 == 0])

multi_list = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

print([col[1] for col in multi_list])
print([multi_list[i][i] for i in range(len(multi_list))])

def is_prime(num):
    for i in range(2,num):
        if num % i == 0:
            return False
    return True

def gen_primes(max_number):
    for num in range(2,max_number):
        if is_prime(num):
            yield num

print(list(gen_primes(50)))

print([x for x in range(2,30) if is_prime(x)])

double = (x * 2 for x in range(10))
print("Double: ",next(double))
print("Double: ",next(double))
print("Double: ",next(double))

for num in double:
    print(num, end = " ")
print()
