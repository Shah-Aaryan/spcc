macro = []

print("Enter macro program line by line. Type END to stop input.")

while True:

    line = input()

    if line.lower() == "end":
        break

    macro.append(line)

deftab = []
namtab = []

inside_macro = False
start = 0

for line in macro:

    if line == "MACRO":
        inside_macro = True
        continue

    if inside_macro:

        deftab.append(line)

        if len(deftab) == 1:
            name = line.split()[0]
            start = 0

        if line == "MEND":
            end = len(deftab)-1
            namtab.append((name, start, end))
            inside_macro = False

print("\nDEFTAB")

for i, line in enumerate(deftab):
    print(i, "\t", line)

print("\nNAMTAB")
print("Name\tStart\tEnd")

for n in namtab:
    print(n[0], "\t", n[1], "\t", n[2])