# Simple FOLLOW Set

g={}

n=int(input("Enter number of productions: "))

for _ in range(n):

    l,r=input().split("=")

    g[l]=r.split("|")

f={}

for i in g:
    f[i]=set()

start=list(g.keys())[0]

f[start].add('$')

for l in g:

    for r in g[l]:

        for i in range(len(r)):

            if r[i].isupper():

                if i+1 < len(r):

                    x=r[i+1]

                    if x.islower():
                        f[r[i]].add(x)

                    else:
                        f[r[i]].add(g[x][0][0])

                else:
                    f[r[i]].add('$')

print("\nFOLLOW Sets")

for i in f:
    print(i,":",f[i])