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