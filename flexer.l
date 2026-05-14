%{
#include<stdio.h>
%}

%%

if|else|switch|def|init {
    printf("KEYWORD %s\n",yytext);
}

[0-9]+\.[0-9]+ {
    printf("FLOAT %s\n",yytext);
}

[0-9]+ {
    printf("INTEGER %s\n",yytext);
}

[a-zA-Z_][a-zA-Z0-9_]* {
    printf("IDENTIFIER %s\n",yytext);
}

[+\-*/] {
    printf("OPERATOR %s\n",yytext);
}

. {
    printf("INVALID %s\n",yytext);
}

%%

int yywrap(){
    return 1;
}

int main(){
    yylex();
    return 0;
}

flex flexer.l
gcc lex.yy.c
./a.out