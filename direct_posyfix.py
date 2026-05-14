# Postfix -> Quadruples + Triples

post=input("Enter postfix: ")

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

        # Quadruples
        temp+=1
        name="t"+str(temp)

        qa=a
        qb=b

        if str(a).startswith('('):
            qa="t"+str(int(a[1])+1)

        if str(b).startswith('('):
            qb="t"+str(int(b[1])+1)

        q.append((ch,qa,qb,name))

        # Triples
        t.append((ch,a,b))

        stk.append("("+str(len(t)-1)+")")

print("\nQuadruples:")

for i in q:
    print(i)

print("\nTriples:")

for i,x in enumerate(t):
    print(i,x)