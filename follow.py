# FOLLOW with epsilon

g={}

n=int(input("Enter productions: "))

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

                        first=g[x][0][0]

                        if first!='ε':
                            f[r[i]].add(first)

                        else:
                            f[r[i]].update(f[l])

                else:
                    f[r[i]].update(f[l])

print("\nFOLLOW Sets")

for i in f:
    print(i,":",f[i])