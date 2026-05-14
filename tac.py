exp = input("Enter expression :")

print("Quadrples")
print("op\targ1\targ2\tresult")

stack=[]
temp=1


for ch in   reversed(exp):
    if ch not in ['+',"-",'/','*']:
        stack.append(ch)
    else:
        b=stack.pop()
        a=stack.pop()
        result='t'+str(temp)
        temp+=1
        print(f"{ch}\t{a}\t{b}\t{result}")
        stack.append(result)


stack1=[]
index=0

print("triples")
for ch in reversed(exp):
    if ch not in ['+',"-",'/','*']:
        stack1.append(ch)
    else:
        b=stack1.pop()
        a=stack1.pop()
        
        print(f"{index}\t{ch}\t{a}\t{b}")
        stack1.append(f"({index})")
        index+=1