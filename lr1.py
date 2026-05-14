# LR(1) Parser

action={

(0,'c'):'s3',
(0,'d'):'s4',

(1,'$'):'acc',

(2,'c'):'s6',
(2,'d'):'s7',

(3,'c'):'s3',
(3,'d'):'s4',

(4,'c'):'r3',
(4,'d'):'r3',
(4,'$'):'r3',

(5,'$'):'r1',

(7,'c'):'r3',
(7,'d'):'r3',
(7,'$'):'r3',

(8,'c'):'r2',
(8,'d'):'r2',
(8,'$'):'r2'
}

goto={

(0,'S'):1,
(0,'C'):2,

(2,'C'):5,

(3,'C'):8
}

prod={

1:('S','CC'),
2:('C','cC'),
3:('C','d')
}

stack=[0]

s=input("Enter string: ")

i=0

while True:

    st=stack[-1]
    a=s[i]

    print(stack,"\t",s[i:])

    if (st,a) not in action:
        print("REJECTED")
        break

    act=action[(st,a)]

    if act=='acc':
        print("ACCEPTED")
        break

    elif act[0]=='s':

        stack.append(a)
        stack.append(int(act[1]))

        i+=1

    else:

        n=int(act[1])

        l,r=prod[n]

        stack=stack[:-2*len(r)]

        st=stack[-1]

        stack.append(l)
        stack.append(goto[(st,l)])