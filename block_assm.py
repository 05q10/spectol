blocks = {"DEFAULT": 0}
current = "DEFAULT"

n = int(input("Enter number of lines: "))

for _ in range(n):
    line = input().strip().split()
    if not line:
        continue

    if line[0] == "USE":
        current = line[1]
        if current not in blocks:
            blocks[current] = 0

    elif "RESW" in line:
        blocks[current] += int(line[-1]) * 3

    elif "RESB" in line:
        blocks[current] += int(line[-1])

    elif "WORD" in line:
        blocks[current] += 3

    elif line[0] not in ["START", "END", "COPY"]:
        blocks[current] += 3

# Print Block Table
addr = 1000
print("\nBLOCK TABLE")
for b in blocks:
    print(b, "Start:", addr, "Length:", blocks[b])
    addr += blocks[b]