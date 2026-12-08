import re

randStr = "1. Dog 2. Cat 3. Turtle"
regex = re.compile(r"\d\.\s(Dog|Cat)")
matches = re.findall(regex, randStr)
for i in matches:
    print(i)

randStr = "12345 12345-1234 1234 12346-333"
regex = re.compile(r"(\d{5}-\d{4}|\d{5}\s)")
matches = re.findall(regex, randStr)
for i in matches:
    print(i)

bd = input("Enter your birthdate in (mm-dd-yyyy) : ")
bdRegex = re.search(r"(\d{1,2})-(\d{1,2})-(\d{4})",bd)
print("You were born on: ",bdRegex.group())
print("Birth Month: ",bdRegex.group(1))
print("Birth Day: ",bdRegex.group(2))
print("Birth Year: ",bdRegex.group(3))

match = re.search(r"\d{2}","The chicken weighted 13 lbs")
print("Match: ",match.group())
print("Span: ",match.span())
print("Start: ",match.start())
print("End: ",match.end())

randStr = "December 21 1974"
regex = r"^(?P<month>\w+)\s(?P<day>\d+)\s(?P<year>\d+)"
matches = re.search(regex,randStr)
print("Month: ",matches.group("month"))
print("Day: ",matches.group("day"))
print("Year: ",matches.group("year"))

randStr = "d+b@aol.com a_1@yahoo.co.uk A-100@m-b.INTERNATIONAL"
regex = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
matches = re.findall(regex,randStr)
for match in matches:
    print(match)

randStr = "14125551212 4125551212 (412)5551212 412 555 1212 412-555-1212 1-412-555-1212"
regex = re.compile(r"((1?)(-| ?)(\(\)?(\d{3})(\)|-| |\))-|\)) )?(\d{3})(-| )?(\d{4})")
matches = re.findall(regex,randStr)
for match in matches:
    print(match)