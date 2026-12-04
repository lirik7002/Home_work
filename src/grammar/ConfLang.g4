grammar ConfLang;

program
    : statement* EOF
    ;

statement
    : constDecl
    ;

constDecl
    : CONST NAME ASSIGN value SEMI
    ;

value
    : number
    | string
    | array
    | dictionary
    | constRef
    ;

number
    : NUMBER
    ;

string
    : STRING
    ;

array
    : LBRACE (value DOT)* value DOT? RBRACE
    ;

dictionary
    : LBRACKET (pair COMMA)* pair COMMA? RBRACKET
    ;

pair
    : NAME ARROW value
    ;

constRef
    : DOLLAR NAME DOLLAR
    ;

CONST    : 'const';
ASSIGN   : '=';
SEMI     : ';';
LBRACE   : '{';
RBRACE   : '}';
LBRACKET : '[';
RBRACKET : ']';
ARROW    : '=>';
COMMA    : ',';
DOT      : '.';
DOLLAR   : '$';

NUMBER
    : [+-]? [0-9]+ ('.' [0-9]*)? ([eE] [+-]? [0-9]+)
    ;

STRING
    : 'q(' (~[()] | '(' ~[()]* ')')* ')'
    ;

NAME
    : [a-zA-Z] [a-zA-Z0-9]*
    ;

LINE_COMMENT
    : '"' ~[\r\n]* -> skip
    ;

WS
    : [ \t\r\n]+ -> skip
    ;
