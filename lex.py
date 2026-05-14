# Simple Lexical Analyser

keywords = ["if","else","switch","def","init","for","while","return"]

tokens = input("Enter code: ").split()

for t in tokens:

    if t in keywords:
        print("<KEYWORD> :", t)

    elif t.isidentifier():
        print("<IDENTIFIER> :", t)

    elif t.replace('.','',1).isdigit():

        if '.' in t:
            print("<FLOAT> :", t)
        else:
            print("<INTEGER> :", t)

    elif t in ['+','-','*','/','%','==','!=','>','<','>=','<=','&&','||']:
        print("<OPERATOR> :", t)

    elif t[0]=='"' and t[-1]=='"':
        print("<STRING> :", t)

    else:
        print("<UNKNOWN> :", t)