# Quadruples and Triples

prec={'+':1,'-':1,'*':2,'/':2}

exp=input("Enter infix: ")

post=[]
stack=[]

# Infix -> Postfix
for ch in exp:

    if ch.isalnum():
        post.append(ch)

    elif ch=='(':
        stack.append(ch)

    elif ch==')':

        while stack[-1]!='(':
            post.append(stack.pop())

        stack.pop()

    else:

        while stack and stack[-1]!='(' and prec[stack[-1]]>=prec[ch]:
            post.append(stack.pop())

        stack.append(ch)

while stack:
    post.append(stack.pop())

print("Postfix:",''.join(post))

# Quadruples + Triples

stk=[]
q=[]
t=[]

temp=0

for ch in post:

    if ch.isalnum():
        stk.append(ch)

    else:

        b=stk.pop()
        a=stk.pop()

        # Quadruple
        temp+=1
        name="t"+str(temp)

        qa=a
        qb=b

        if str(a).startswith('('):
            qa="t"+str(int(a[1])-1+1)

        if str(b).startswith('('):
            qb="t"+str(int(b[1])-1+1)

        q.append((ch,qa,qb,name))

        # Triple
        t.append((ch,a,b))

        stk.append("("+str(len(t)-1)+")")

print("\nQuadruples:")

for i in q:
    print(i)

print("\nTriples:")

for i,x in enumerate(t):
    print(i,x)