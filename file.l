%{
#include<stdio.h>
%}

%%
int|switch|for|while     { printf("Reserved Word : %s\n", yytext); }
[0-9]+                   { printf("Number : %s\n", yytext); }
[a-zA-Z_][a-zA-Z0-9_]*   { printf("Identifier : %s\n", yytext); }
.                        ;
%%

int main()
{
    yylex();
    return 0;
}

int yywrap()
{
    return 1;
}