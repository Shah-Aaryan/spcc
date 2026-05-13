input_string = input("Enter string: ")

stack = ""

input_string += "$"

i = 0

print("\nStack\tInput\tAction")

while i < len(input_string):

    # SHIFT

    stack += input_string[i]

    print(stack, "\t",
          input_string[i+1:], "\t",
          "Shift", input_string[i])

    # F -> i

    while "i" in stack:

        pos = stack.find("i")

        stack = stack[:pos] + "F" + stack[pos+1:]

        print(stack, "\t",
              input_string[i+1:], "\t",
              "Reduce F->i")

    # T -> F

    while "F" in stack:

        pos = stack.find("F")

        stack = stack[:pos] + "T" + stack[pos+1:]

        print(stack, "\t",
              input_string[i+1:], "\t",
              "Reduce T->F")

    # E -> T

    while "T" in stack:

        pos = stack.find("T")

        stack = stack[:pos] + "E" + stack[pos+1:]

        print(stack, "\t",
              input_string[i+1:], "\t",
              "Reduce E->T")

    # E -> E+E

    while "E+E" in stack:

        pos = stack.find("E+E")

        stack = stack[:pos] + "E" + stack[pos+3:]

        print(stack, "\t",
              input_string[i+1:], "\t",
              "Reduce E->E+T")

    # E -> E*E

    while "E*E" in stack:

        pos = stack.find("E*E")

        stack = stack[:pos] + "E" + stack[pos+3:]

        print(stack, "\t",
              input_string[i+1:], "\t",
              "Reduce T->T*F")

    i += 1

# FINAL CHECK

if stack == "E$":

    print("\nAccepted")

else:

    print("\nRejected")