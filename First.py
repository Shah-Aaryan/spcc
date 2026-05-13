grammar = {
    "E": ["TR"],
    "R": ["+TR", "#"],
    "T": ["FY"],
    "Y": ["*FY", "#"],
    "F": ["(E)", "i"]
}

first = {}

def find_first(symbol):
    if symbol not in grammar:
        return {symbol}

    result = set()

    for production in grammar[symbol]:
        result |= find_first(production[0])

    return result

for nonterminal in grammar:
    first[nonterminal] = find_first(nonterminal)

print(first)