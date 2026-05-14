prec = {'+':1,'-':1,'*':2,'/':2}

exp = input("Enter infix: ")

# Step 1: Reverse + swap brackets
rev = exp[::-1]
rev = rev.replace('(', '#').replace(')', '(').replace('#', ')')

# Step 2: Infix → Postfix (on reversed)
post, stack = [], []

for ch in rev:
    if ch.isalnum():
        post.append(ch)
    elif ch == '(':
        stack.append(ch)
    elif ch == ')':
        while stack[-1] != '(':
            post.append(stack.pop())
        stack.pop()
    else:
        while stack and stack[-1] != '(' and prec.get(stack[-1],0) >= prec.get(ch,0):
            post.append(stack.pop())
        stack.append(ch)

while stack:
    post.append(stack.pop())

# Step 3: Reverse postfix → prefix
prefix = post[::-1]
print("Prefix:", ''.join(prefix))

# Step 4: Quadruples + Triples (same logic)
stk, q, t = [], [], []
temp = 0

for ch in prefix[::-1]:   # process like postfix
    if ch.isalnum():
        stk.append(ch)
    else:
        a, b = stk.pop(), stk.pop()
        temp += 1
        name = "t"+str(temp)
        q.append((ch,a,b,name))
        t.append((ch,a,b))
        stk.append(name)

print("\nQuadruples:")
for i in q:
    print(i)

print("\nTriples:")
for i,x in enumerate(t):
    print(i, x)