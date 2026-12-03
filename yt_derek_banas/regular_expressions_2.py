import re
randStr = "cat cats"
regex = re.compile("[cat]+s?")
matches = re.findall(regex,randStr)
for i in matches:
    print(i,end = " ")
print()

randStr = "doctor doctors doctor's"
regex = re.compile("[doctor]+['s]*")
matches = re.findall(regex,randStr)
for i in matches:
    print(i,end = " ")
print()

randStr = '''Just some words
and some more\r\n
and more
'''
regex = re.compile("[\w\s]+[\r]?\n")
matches = re.findall(regex,randStr)
for i in matches:
    print(i,end = " ")
print()

randStr = "<name>Life on Mars</name><name>Freaks and Geeks</name>"
#regex = re.compile("<name>.*</name>")
regex = re.compile("<name>.*?</name>")
matches = re.findall(regex,randStr)
for i in matches:
    print(i,end = " ")
print()

randStr = "ape at the apex"
regex = re.compile(r"\bape\b")
matches = re.findall(regex,randStr)
print(len(matches))
for i in matches:
    print(i,end = " ")
print()

# ^ : Beginning of the string
# $ : Ending of the string

# randStr = "Match everything up to @"
# randstr = "@ Get this string"
# regex = re.compile(r"^.*[^@]")
randStr = '''Ape is big
Turtle is slow
Cheetah is fast
'''
# regex = re.compile(r"[^@\s].*$")
regex = re.compile(r"(?m)^.*?\s")
matches = re.findall(regex,randStr)
print(len(matches))
for i in matches:
    print(i,end = " ")
print()

# randStr = "My number is 412-555-1212 412-555-1213 412-555-1214"
randStr = "My number is 412-555-1212"
# regex = re.compile(r"412-(.*)")
# regex = re.compile(r"412-(.{8})")
regex = re.compile(r"412-(.*)-(.*)")
matches = re.findall(regex,randStr)
print(len(matches))
for i in matches:
    print(i)
print(matches[0][0])
print(matches[0][1])