symtab = {}
extdef = []
extref = []

n = int(input("Enter number of lines: "))
loc = 0

for _ in range(n):
    line = input().replace(",", " ").split()
    if not line:
        continue

    if len(line) > 1 and line[1] == "START":
        loc = int(line[2])

    elif line[0] == "EXTDEF":
        extdef = line[1:]

    elif line[0] == "EXTREF":
        extref = line[1:]

    elif line[0] != "END":
        # label present
        if len(line) > 1 and line[0] not in ["ADD","SUB","MUL","DIV"]:
            symtab[line[0]] = loc

        loc += 3

# D Record
print("D^", end="")
for s in extdef:
    print(s, "^" + format(symtab[s], "06d"), end="")
print()

# R Record
print("R^", " ^ ".join(extref), "^")

# Symbol Table
print("\nLocal Symbol Table")
print("Symbol\tValue")
for s in symtab:
    print(s, format(symtab[s], "06d"))