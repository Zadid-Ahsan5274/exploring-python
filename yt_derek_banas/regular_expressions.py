import re
if re.search("ape.","The ape was at the apex"):
    print("There is an ape")
allApes = re.findall("ape.","There is an ape at the apex")
for i in allApes:
    print(i)
theStr = "The ape was at the apex"
for i in re.finditer("ape",theStr):
