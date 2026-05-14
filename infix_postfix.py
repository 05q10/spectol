prec = {'+':1,'-':1,'*':2,'/':2}

exp = input("Enter infix: ")
post, stack = [], []

# Infix → Postfix
for ch in exp:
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

print("Postfix:", ''.join(post))

# Quadruples + Triples
stk, q, t = [], [], []
temp = 0

for ch in post:
    if ch.isalnum():
        stk.append(ch)
    else:
        b, a = stk.pop(), stk.pop()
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