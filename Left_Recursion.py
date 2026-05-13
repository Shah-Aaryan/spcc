gram = {
    "A": ["Aa", "b"]
}

for lhs in gram:
    alpha = []
    beta = []

    for rule in gram[lhs]:
        if rule.startswith(lhs):
            alpha.append(rule[len(lhs):])
        else:
            beta.append(rule)

    if alpha:
        print(lhs, "->", end=" ")
        for b in beta:
            print(b + lhs + "'", end=" | ")

        print()

        print(lhs + "'", "->", end=" ")
        for a in alpha:
            print(a + lhs + "'", end=" | ")

        print("ε")