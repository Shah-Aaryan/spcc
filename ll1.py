def print_stack(st):

    temp = ""

    for ch in st:
        temp += ch

    print(temp, end="")


input_string = input("Enter string: ")

input_string += "$"

stack = []

stack.append('$')
stack.append('E')

i = 0

print("\nStack\tInput\tAction")

while len(stack) > 0:

    print_stack(stack)

    print("\t", input_string[i:], end="\t")

    top = stack.pop()

    ch = input_string[i]

    # MATCH

    if top == ch:

        print("Match", ch)

        if top == '$':

            print("\nString Accepted")

            break

        i += 1

    # E -> TX

    elif top == 'E' and (ch == 'i' or ch == '('):

        print("E -> TX")

        stack.append('X')
        stack.append('T')

    # X -> +TX

    elif top == 'X' and ch == '+':

        print("X -> +TX")

        stack.append('X')
        stack.append('T')
        stack.append('+')

    # X -> e

    elif top == 'X' and (ch == ')' or ch == '$'):

        print("X -> e")

    # T -> FY

    elif top == 'T' and (ch == 'i' or ch == '('):

        print("T -> FY")

        stack.append('Y')
        stack.append('F')

    # Y -> *FY

    elif top == 'Y' and ch == '*':

        print("Y -> *FY")

        stack.append('Y')
        stack.append('F')
        stack.append('*')

    # Y -> e

    elif top == 'Y' and (ch == '+' or ch == ')' or ch == '$'):

        print("Y -> e")

    # F -> i

    elif top == 'F' and ch == 'i':

        print("F -> i")

        stack.append('i')

    # F -> (E)

    elif top == 'F' and ch == '(':

        print("F -> (E)")

        stack.append(')')
        stack.append('E')
        stack.append('(')

    else:

        print("Reject")

        break