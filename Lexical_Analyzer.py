keywords = ["int", "switch", "while", "for"]

s = input("Enter statement: ").split()

for word in s:
    if word in keywords:
        print(word, "-> Keyword")

    elif word.isdigit():
        print(word, "-> Number")

    elif word[0].isalpha() or word[0] == "_":
        print(word, "-> Identifier")
