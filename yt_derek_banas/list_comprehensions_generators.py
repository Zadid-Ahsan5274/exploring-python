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