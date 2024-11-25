from antlr4 import FileStream, CommonTokenStream
from EsonLexer import EsonLexer
from EsonParser import EsonParser
from EsonVisitor import EsonVisitor
import datetime
import json
import sys
import math



def parse_time(time):
    return datetime.datetime.strptime(
        time,
        '%H:%M:%S.%f' if '.' in time[:15] else '%H:%M:%S')


def parse_date(date):
    return datetime.datetime.fromisoformat(date)


def parse_datetime(dt):
    d, t = dt.split('T')
    d = parse_date(d)
    t = parse_time(t)
    return datetime.datetime.combine(d.date(), t.time())


def format_time(time):
    return time.strftime('%H:%M:%S.%f')


def format_date(date):
    return date.strftime('%Y-%m-%d')


def format_datetime(dt):
    return dt.strftime('%Y-%m-%dT%H:%M:%S.%f')


class Visitor(EsonVisitor):
     # Visit a parse tree produced by EsonParser#eson.
    def visitEson(self, ctx:EsonParser.EsonContext):
        return self.visit(ctx.esonval())

    # Visit a parse tree produced by EsonParser#esonval.
    def visitEsonval(self, ctx:EsonParser.EsonvalContext):
        return self.visitChildren(ctx)

    # Visit a parse tree produced by EsonParser#expr.
    def visitExpr(self, ctx:EsonParser.ExprContext):
        if ctx.tonumber():
            return self.visit(ctx.tonumber())
        
        if not ctx.op:
            left = self.visit(ctx.expr()[0])
            right = self.visit(ctx.expr()[1])
           
            return  left + right
        
        op = {
            '+': lambda a : + a ,
            '-': lambda a :  - a ,
            '*': lambda a, b: a * b,
            '/': lambda a, b: a / b,
        } 
        
        if ctx.op.text == '/' or  ctx.op.text == '*' : 
            left = self.visit(ctx.expr()[0])
            right = self.visit(ctx.expr()[1])
            return op[ctx.op.text](left,right)
        
        if ctx.op.text == '(' :
            return self.visit(ctx.expr()[0])
       
        if ctx.op.text == 'sin' :
            return math.sin(self.visit(ctx.expr()[0]))
        
        if ctx.op.text == 'cos' :
            return math.cos(self.visit(ctx.expr()[0]))

        left = self.visit(ctx.expr()[0])
        right = self.visit(ctx.expr()[1])

        for i in reversed(ctx.op.text):
            right =  op[i](right)
        
        return  left + right

       



    # Visit a parse tree produced by EsonParser#tonumber.
    def visitTonumber(self, ctx:EsonParser.TonumberContext):
        if str(ctx.val.text).startswith('-0x') or str(ctx.val.text).startswith('+0x') or str(ctx.val.text).startswith('0x')   :   
            return int(ctx.val.text,16)
        elif '.' in str(ctx.val.text) or 'e' in str(ctx.val.text) :
            return float(ctx.val.text)
        elif str(ctx.val.text).startswith('+0') or str(ctx.val.text).startswith('-0') or str(ctx.val.text).startswith('0')   :
            return int(ctx.val.text,8)
        return int(ctx.val.text)


    # Visit a parse tree produced by EsonParser#tostring.
    def visitTostring(self, ctx:EsonParser.TostringContext):
        if ctx.val.text[0] == '\'' :
            out = ctx.val.text
            out = out.replace('\\\'' , '\'')
            return   '"' + out[1:-1] +'"'
        
        if ctx.val.text[0] == '"' :
            out = ctx.val.text
            out = out.replace('\\\'' , '\'')
            return  out

        return '"' +   str(ctx.val.text) +  '"' 


    # Visit a parse tree produced by EsonParser#date.
    def visitDate(self, ctx:EsonParser.DateContext):
        return  '"' + str(format_date(parse_date(ctx.val.text))) + '"'


    # Visit a parse tree produced by EsonParser#time.
    def visitTime(self, ctx:EsonParser.TimeContext):
        return  '"' + str(format_time(parse_time(ctx.val.text))) + '"'


    # Visit a parse tree produced by EsonParser#datetime.
    def visitDatetime(self, ctx:EsonParser.DatetimeContext):
        return '"' + str(format_datetime(parse_datetime(ctx.val.text))) + '"'

    # Visit a parse tree produced by EsonParser#list.
    def visitList(self, ctx:EsonParser.ListContext):
        out = '[ '
        for val in ctx.esonval():
            out += str(self.visit(val)) + ' , \n' 

        if len(out) > 3 :
            out = out[0:-3]
        out += ' \n ] \n '
        return out

    # Visit a parse tree produced by EsonParser#bool.
    def visitBool(self, ctx:EsonParser.BoolContext):
        return ctx.val.text


    # Visit a parse tree produced by EsonParser#null.
    def visitNull(self, ctx:EsonParser.NullContext):
        return ctx.val.text


    # Visit a parse tree produced by EsonParser#dict.
    def visitDict(self, ctx:EsonParser.DictContext):
        out = '{ '
        for val in ctx.keyvaluepair():
            out += str(self.visit(val)) + ' , \n'

        if len(out) > 3 : 
            out = out[0:-3]
        out += ' \n } \n '
        return out


    # Visit a parse tree produced by EsonParser#keyvaluepair.
    def visitKeyvaluepair(self, ctx:EsonParser.KeyvaluepairContext):
        if ctx.key.text[0] == '"' and ctx.key.text[-1] == '"' and len(ctx.key.text) != 1 :
            return  ctx.key.text+ ' : ' + str(self.visit(ctx.esonval()))
        return   '"' + ctx.key.text + '"' + ' : ' + str(self.visit(ctx.esonval()))

    pass


in_stream = FileStream('input.eson')
lexer = EsonLexer(in_stream)
stream = CommonTokenStream(lexer)
parser = EsonParser(stream)
tree = parser.eson()
visitor = Visitor()
result =  json.loads(visitor.visit(tree))
json.dump(result, sys.stdout, indent='  ', sort_keys=True)
