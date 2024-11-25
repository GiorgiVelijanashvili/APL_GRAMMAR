grammar Eson;


SPACE  : [ \t\n] -> skip;
COMEMNT :  '#' ~[\r\n]* -> skip;

// my lexer grammar here.

// INTEGER : OCTAL DECIMAL OR HECXADECIMAL FORMAT
INTEGER  : ('+' | '-')?  DECIMAL 
    | ('+' | '-')?  OCTAL 
    | ('+' | '-')?  HEXADECIMAL;

fragment DECIMAL  : '0' 
    | [1-9] [0-9]*;
fragment OCTAL    : '0'[0-7]+;

fragment HEXADECIMAL      : '0x' HEXSYM+;
fragment HEXSYM           : [0-9a-fA-F];

fragment DIGIT    : [0-9];

// FLOATING POINT NUMBER
FLOAT    :  ('+' | '-')? ([0-9]* '.' [0-9]+ | [0-9]+ '.' [0-9]* ) (  'e'('+'|'-')? DECIMAL)? 
    | ('+' | '-') ? ([0-9]* 'e' ('+'|'-')? DECIMAL); 

fragment FLOATWITHOUTEXP : ([0-9]* '.' [0-9]+ | [0-9]+ '.' [0-9]* ) ;



//CHARACHTER
fragment ESCAPEDCHARACHTER : ~['\\'] 
    | ('\\n' | '\\t' | '\\\'' | '\\\\' | '\\"') 
    | '\\u' HEXSYM HEXSYM HEXSYM HEXSYM ;

CHAR : '\'' ESCAPEDCHARACHTER '\'';

fragment STRINGESCAPED : ~('\\' | '"')
    | ('\\n' | '\\t' | '\\\'' | '\\\\' | '\\"') 
    | '\\u' HEXSYM HEXSYM HEXSYM HEXSYM ;


//STRING
STRING : '"' STRINGESCAPED* '"';

//DATE
DATE : DIGIT DIGIT DIGIT DIGIT '-' ( '1' [0-2]  | '0' [1-9]) '-' ( '3' [0-1]  | [1-2] [0-9] | '0' [1-9]);

//TIME
TIME : ([0-1][0-9] | '2' [0-3]) ':' ([0-5][0-9]) ':' ( [0-5][0-9]) ('.'DECIMAL+)?;

//DATETIME
DATETIME : DATE 'T' TIME;

//DURATION
DURATION : ('+'|'-') ?(DECIMAL | FLOATWITHOUTEXP)  DURATIONSUF;

DURATIONSUF : 'ns' 
    | 'us' 
    | 'ms' 
    | 's' 
    | 'm' 
    | 'h';

//BOOLEAN
BOOLEAN : 'true' 
    | 'false';
//NULL
NULL : 'null';
//SYMBOL
SYMBOL : [a-zA-Z] ([a-zA-Z] | [0-9] | '-' | '_')* ;





//parser rules 

eson : esonval EOF;
esonval : list 
    | dict 
    | expr
    | tostring
    | date
    | time
    | datetime 
    | bool
    | null
    ;


expr : op='(' expr ')'
    | expr op = ('*'|'/')  expr
    | expr op = ('+' | '-' )*  expr
    | op = 'sin' '(' expr ')'
    | op = 'cos' '(' expr ')'
    | tonumber
    ;



tonumber :  ( val=INTEGER | val=FLOAT); 

tostring : val=CHAR
    | val=SYMBOL
    | val=STRING;

    
bool : val=BOOLEAN;

null : val=NULL;

date : val=DATE ;

time : val=TIME;

datetime : val=DATETIME;

list : ('[' (esonval ',')* esonval ','? ']'  ) 
    | '[' ']';

dict : ('{' (keyvaluepair ',')*  keyvaluepair? '}'  ) 
    | '{' '}';

keyvaluepair : key=(SYMBOL | STRING) '=' val = esonval;
 

