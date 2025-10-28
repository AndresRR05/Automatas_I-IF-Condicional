# calculadora_app/antlr/interpreter.py
from antlr4 import InputStream, CommonTokenStream
from .CalculadoraLexer import CalculadoraLexer
from .CalculadoraParser import CalculadoraParser
from .CalculadoraVisitor import CalculadoraVisitor

class EvalVisitor(CalculadoraVisitor):
    def __init__(self):
        super().__init__()
        self.variables = {}

    # Asignación: ID '=' expresion ';'
    def visitAsignacion(self, ctx):
        nombre = ctx.ID().getText()
        valor = self.visit(ctx.expresion())
        self.variables[nombre] = valor
        return valor

    # expresion: termino (('+' | '-') termino)*
    def visitExpresion(self, ctx):
        # primero término
        resultado = self.visit(ctx.termino(0))
        # recorrer operadores y términos siguientes
        for i in range(1, len(ctx.termino())):
            op = ctx.getChild(2*i-1).getText()  # operador entre términos
            right = self.visit(ctx.termino(i))
            if op == '+':
                resultado = resultado + right
            else:
                resultado = resultado - right
        return resultado

    # termino: factor (('*' | '/') factor)*
    def visitTermino(self, ctx):
        resultado = self.visit(ctx.factor(0))
        for i in range(1, len(ctx.factor())):
            op = ctx.getChild(2*i-1).getText()
            right = self.visit(ctx.factor(i))
            if op == '*':
                resultado = resultado * right
            else:
                # protección básica división por cero
                if right == 0:
                    raise ZeroDivisionError("División por cero")
                resultado = resultado / right
        return resultado

    # factor: NUM | ID | '(' expresion ')'
    def visitFactor(self, ctx):
        if ctx.NUM():
            return int(ctx.NUM().getText())
        elif ctx.ID():
            name = ctx.ID().getText()
            return self.variables.get(name, 0)
        else:
            # '(' expresion ')'
            return self.visit(ctx.expresion())

    # condicion: expresion ('>' | '<' | '==' | '!=') expresion
    def visitCondicion(self, ctx):
        left = self.visit(ctx.expresion(0))
        right = self.visit(ctx.expresion(1))
        op = ctx.getChild(1).getText()
        if op == '>': return left > right
        if op == '<': return left < right
        if op == '==': return left == right
        if op == '!=': return left != right
        return False

    # condicional: 'if' '(' condicion ')' '{' stat* '}'
    def visitCondicional(self, ctx):
        cond = self.visit(ctx.condicion())
        if cond:
            for s in ctx.stat():
                self.visit(s)
        return None

    # nodo raíz: prog
    def visitProg(self, ctx):
        for s in ctx.stat():
            self.visit(s)
        return self.variables

# función auxiliar para ejecutar el código fuente (string)
def ejecutar_codigo(codigo):
    input_stream = InputStream(codigo)
    lexer = CalculadoraLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = CalculadoraParser(stream)
    tree = parser.prog()
    visitor = EvalVisitor()
    res = visitor.visit(tree)
    return res