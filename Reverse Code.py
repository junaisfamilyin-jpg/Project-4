class reverse:
    def __init__(self, s = ""):
        self.s = s

    def get_reverse(self):
        rever = ""
        for i in self.s:
            rever = i + rever
        return rever


word = input("Enter a word: ")
obj = reverse(word)

print("Reversed string is:", obj.get_reverse())