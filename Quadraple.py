exp = "ab+c*"

stack = []
temp = 1

for ch in exp:

    if ch.isalnum():
        stack.append(ch)

    else:
        op2 = stack.pop()
        op1 = stack.pop()

        res = "t" + str(temp)
        temp += 1

        print(ch, op1, op2, res)

        stack.append(res)
