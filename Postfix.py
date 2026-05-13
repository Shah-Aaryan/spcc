precedence = {'+':1, '-':1, '*':2, '/':2}

stack = []
output = ""

exp = input("Enter expression: ")

for ch in exp:

    if ch.isalnum():
        output += ch

    elif ch in precedence:

        while stack and precedence.get(stack[-1],0) >= precedence[ch]:
            output += stack.pop()

        stack.append(ch)

while stack:
    output += stack.pop()

print("Postfix:", output)