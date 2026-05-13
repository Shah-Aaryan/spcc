grammar = {
    "E": ["TR"],
    "R": ["+TR", "#"],
    "T": ["FY"],
    "Y": ["*FY", "#"],
    "F": ["(E)", "i"]
}

follow = {
    "E": {"$"},
    "R": set(),
    "T": set(),
    "Y": set(),
    "F": set()
}

follow["T"].add("+")
follow["F"].add("*")
follow["R"].add("$")
follow["Y"].add("+")
follow["Y"].add("$")

print(follow)