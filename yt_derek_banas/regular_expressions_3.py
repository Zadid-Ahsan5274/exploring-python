import re

''' randStr = "the cat cat fell out the window"
regex = re.compile(r"(\b\w+)\s+\1")
matches = re.findall(regex,randStr)
print("Matches: ",len(matches))

for match in matches:
    print(match) '''

'''
randStr = "<a href='#'><b>The Link</b></a>"
regex = re.compile(r"<b>(.*?)</b>")
randStr = re.sub(regex,r"\1",randStr)
print(randStr)
matches = re.findall(regex,randStr)
print("Matches: ",len(matches))

for match in matches:
    print(match) '''

randStr = "412-555-1212"
regex = re.compile(r"([\d]{3})-([\d]{3}-[\d]{4})")
matches = re.findall(regex,randStr)
randstr = re.sub(regex,r"(\1)\2",randStr)
print("Matches: ",len(matches))

for match in matches:
    print(match)

'''randstr = "https://www.youtube.com/ https://www.google.com/"
regex = re.compile(r"(https?://([\w.]+))")
randstr = re.sub(regex,r"<a href='\1'></a>\n".randstr)'''

rand_str = "One two three four"
regex = re.compile(r"\w+(?=\b)")
matches = re.findall(regex,rand_str)
for i in matches:
    print(i)

fruits = "1. Bread 2. Apples 3. Lettuce"
regex = re.compile(r"(?<=\d.\s)\w+")
matches = re.findall(regex,fruits)
for i in matches:
    print(i)

randStr = "<h1>I'm important</h1> <h1>So am I</h1>"
regex = re.compile(r"(?<=<h1>).+?(?=<h1>)")
matches = re.findall(regex,randStr)
for i in matches:
    print(i)

# (?!expression): Negative Look Ahead
# (?<!expression): Negative Look Behind

randStr = "8 Apples $3, 1 Bread $1, 1 Cereal $4"
regex = re.compile(r"(?<!\$)\d+")
matches = re.findall(regex,randStr)
print(len(matches))
matches = [int(i) for i in matches]

from functools import reduce
print("Total items: {}".format(reduce((lambda x,y:x+y),matches)))