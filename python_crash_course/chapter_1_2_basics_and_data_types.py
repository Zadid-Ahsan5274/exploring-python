print("Hello Python Interpreter!")
print("Hello, World!")
print("Hello Python world!")

# variables
message = "Hello Python crash course world and reader using variable!"
print(message)

# strings
# "This is a string"
# "This is also a string"
# 'I told my friend, "Python is my favourite programming language!"'
# "The language 'Python' is named after Monty Python, not the snake."
# "One of Python's strengths is its diverse and supportive community."

name = "ada lovelace"
title = name.title()
print(title)
print(title.upper()+ " "+title.lower())

first_name = "ada"
last_name = "lovelace"
full_name = first_name+" "+last_name
print(full_name)
message = "Hello, "+full_name.title()+"!"
print(message)
print("\tPython")
print("Languages:\nPython\nJava\nJavaScript")
print("Languages:\n\tPython\n\tJava\n\tJavaScript")
favourite_language = 'python        '
print(favourite_language.rstrip())
print(favourite_language.lstrip())
print(favourite_language.strip())
message = "One of python's strengths is it's diverse community!"
print(message)
# message = 'One of python's strengths is it's diverse community!' error
# print(message)

# numbers
print(5+3)
print(12-4)
print(4*2)
print(16/2)
print(2**3)
print(35%9)
favourite_number = 11
print("Your favourite number is",favourite_number)

print(3/2)
print(3.0/2)
print(3/2.0)
print(3.0/2.0)
print(3/2)

age = 23
message = "Happy "+str(age)+"rd birthday"
print(message)

print(0.1+0.1)
print(0.2+0.2)
print(2*0.1)
print(2*0.2)
print(0.2+0.1)
print(3*0.1)
print(2+3*4)
print(2+(3*4))
print(3**2)
print(3**3)
print(10**6)
print(2+3)
print(3-2)
print(2*3)
print(3/2)

name = "Eric Goldy"
print("Hello "+name+" would you like to learn some Python today?")
print(name.upper()+" "+name.lower()+" "+name.title())
print('Albert Einstein once said, "A person who never made a mistake never tried anything new."')
famous_person = "Albert Einstein"
quote = famous_person+' once said, "A person who never made a mistake never tried anything new."'
print(quote)
person_name = "    John Doe    "
print(person_name.lstrip())
print(person_name.rstrip())
print(person_name.strip())
print("Albert\n\tEinstein\n\tJohn\n\t")