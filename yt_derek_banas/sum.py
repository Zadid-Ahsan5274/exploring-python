# sum.py
class sum:

    @staticmethod
    def getSum(*args):
        sum = 0
        for i in args:
            sum = sum + i
        return sum
def main():
    print("Sum: ",Sum.getSum(1,2,3,4,5))
main()

class Dog:
    num_of_dogs = 0

    def __init__(self,name="Unknown"):
        self.name = name
        Dog.num_of_dogs += 1

    @staticmethod
    def getNumOfDogs():
        print("There are currently {} number of dogs.".format(Dog.num_of_dogs))

def main():
    spot = Dog("Spot")
    duog = Dog("Duog")
    spot.getNumOfDogs()
    duog.getNumOfDogs()

main()
