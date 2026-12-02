import re
if re.search("ape.","The ape was at the apex"):
    print("There is an ape")
allApes = re.findall("ape.","There is an ape at the apex")
for i in allApes:
    print(i)
theStr = "The ape was at the apex"
for i in re.finditer("ape.",theStr):
    locTuple = i.span()
    print(locTuple)
    print(theStr[locTuple[0]:locTuple[1]])

animalStr = "Cat rat mat pat"
allAnimals = re.findall("[Ccrmfp]at",animalStr)
for i in allAnimals:
    print(i, end=" ")
print()

# someAnimals = re.findall("[c-mC-M]at",animalStr)
someAnimals = re.findall("[^Cr]at",animalStr)
for i in someAnimals:
    print(i, end=" ")
print()

owlFood = "mat cat rat pat"
regex = re.compile("[cr]at")
owlFood = regex.sub("owl",owlFood)
print(owlFood)

randomString = "Here is \\stuff"
print("Find \\stuff: ",re.search(r"\\stuff",randomString))

randomString = "F.B.I. I.R.S. CIA"
print("Matches: ",len(re.findall(".\..\..\.",randomString)))

randomString = '''This is a long
string that goes
on for many lines
'''
print(randomString)

regex = re.compile("\n")
randStr = regex.sub(" ",randomString)
print(randStr)

randStr = "12345"
print("Matches: ",len(re.findall("\d{2}",randStr)))

numStr = "123 12345 123456 1234567"
print("Matches: ",len(re.findall("\d{5,7}",numStr)))

phoneNumber = "412-555-1212"
if re.search("\w{3}-\w{3}-\w{4}",phoneNumber):
    print("It is a phone number")

if re.search("\w{2,20}","Ultraman"):
    print("It is a valid name")

if re.search("\w{2,20}\s\w{2,20}","Toshio Muramatsu"):
    print("It is valid")

print("Matches: ",len(re.findall("a+","a as ape bug")))

emailList = "db@aol.com m@.com @apple.com db@.com"
print("Email matches: ",len(re.findall("[\w._%+-]{1,20}@[\w.-]{2,20}.[A-Za-z]{2,3}",emailList)))