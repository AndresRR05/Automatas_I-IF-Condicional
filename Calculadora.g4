grammar Calculadora;

prog:   stat+ ;

stat:   asignacion
      | condicional
      ;

asignacion: ID '=' expresion ';' ;

condicional: 'if' '(' condicion ')' '{' stat* '}' ;

expresion: termino (('+' | '-') termino)* ;
termino:   factor (('*' | '/') factor)* ;
factor:    NUM | ID | '(' expresion ')' ;

condicion: expresion ('>' | '<' | '==' | '!=') expresion ;

ID:   [a-zA-Z_][a-zA-Z_0-9]* ;
NUM:  [0-9]+ ;
WS:   [ \t\r\n]+ -> skip ;