# --------------------------------
# LR(0) SHIFT REDUCE PARSER
# Grammar:
#
# E -> E+T | T
# T -> T*F | F
# F -> i
# --------------------------------

input_string = input("Enter string: ")

input_string += "$"

stack = ""

i = 0

print("\nStack\tInput\tAction\n")

while i < len(input_string):

    # SHIFT

    stack += input_string[i]

    print(stack, "\t",
          input_string[i+1:], "\t",
          "Shift", input_string[i])

    reduced = True

    while reduced:

        reduced = False

        # F -> i

        if "i" in stack:

            pos = stack.rfind("i")

            stack = stack[:pos] + "F" + stack[pos+1:]

            print(stack, "\t",
                  input_string[i+1:], "\t",
                  "Reduce F -> i")

            reduced = True

        # T -> F

        elif "F" in stack:

            pos = stack.rfind("F")

            stack = stack[:pos] + "T" + stack[pos+1:]

            print(stack, "\t",
                  input_string[i+1:], "\t",
                  "Reduce T -> F")

            reduced = True

        # T -> T*F

        elif "T*F" in stack:

            pos = stack.rfind("T*F")

            stack = stack[:pos] + "T" + stack[pos+3:]

            print(stack, "\t",
                  input_string[i+1:], "\t",
                  "Reduce T -> T*F")

            reduced = True

        # E -> T

        elif "T" in stack:

            pos = stack.rfind("T")

            stack = stack[:pos] + "E" + stack[pos+1:]

            print(stack, "\t",
                  input_string[i+1:], "\t",
                  "Reduce E -> T")

            reduced = True

        # E -> E+T

        elif "E+T" in stack:

            pos = stack.rfind("E+T")

            stack = stack[:pos] + "E" + stack[pos+3:]

            print(stack, "\t",
                  input_string[i+1:], "\t",
                  "Reduce E -> E+T")

            reduced = True

    i += 1

# FINAL CHECK


if stack == "E$":

    print("\nACCEPTED")

else:

    print("\nREJECTED")