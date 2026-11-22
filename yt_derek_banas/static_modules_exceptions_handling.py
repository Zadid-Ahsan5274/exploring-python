# from sum import getSum

# print("Sum: ",getSum(1,2,3,4,5))

'''try:
    aList = [1,2,3]
    print(aList[3])
except (IndexError, TypeError, NameError):
    print("IndexError, TypeError, NameError")
except IndexError as e:
    print(e)
finally:
    print("An unknown error occurred")

class DogNameError(Exception):
    def __init__(self,*args,**kwargs):
        Exception.__init__(self,*args,**kwargs)

try:
    dogName = input("What is your dog name?: ")
    if any(char.isdigit() for char in dogName):
        raise DogNameError
except DogNameError:
    print("Your dog name can not contain a number")
finally:
    print("Your dog name is {}".format(dogName))

num1, num2 = input("Enter 2 numbers: ").split()

try:
    quotient = int(num1) / int(num2)
    print("{} / {} = {}".format(num1, num2, quotient))
except ZeroDivisionError as e:
    print(e)
    print("You can not divide by zero")
else:
    print("You cannot divide by zero")
finally:
    print("I execute no matter what...") '''

try:
    my_file = open("mydata3.txt",encoding = "utf-8")
except FileNotFoundError as exception:
    print("That file was not found")
    print(exception.args)
else:
    print("File: ",my_file.read())
    my_file.close()
finally:
    print("Finished working with file")



