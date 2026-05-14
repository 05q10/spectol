

grammar = {}

def first_find(symbol):
    
    if not symbol.isupper() and symbol != 'ε':
        return {symbol}

    result = set()

    for rule in grammar[symbol]:
        
        if rule == 'ε':
            result.add('ε')
            continue

        for ch in rule:
            temp = first_find(ch)

           
            result.update(temp - {'ε'})

            
            if 'ε' not in temp:
                break
        else:
            
            result.add('ε')

    return result


n = int(input("Enter number of productions: "))

for _ in range(n):
    p = input()          
    left, right = p.split("=")
    left = left.strip()
    right = right.strip()

    grammar[left] = [r.strip() for r in right.split("|")]

print("\nFIRST Sets:")

for nt in grammar:
    print(nt, ":", first_find(nt))