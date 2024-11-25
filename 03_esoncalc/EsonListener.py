# Generated from Eson.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .EsonParser import EsonParser
else:
    from EsonParser import EsonParser

# This class defines a complete listener for a parse tree produced by EsonParser.
class EsonListener(ParseTreeListener):

    # Enter a parse tree produced by EsonParser#eson.
    def enterEson(self, ctx:EsonParser.EsonContext):
        pass

    # Exit a parse tree produced by EsonParser#eson.
    def exitEson(self, ctx:EsonParser.EsonContext):
        pass


    # Enter a parse tree produced by EsonParser#esonval.
    def enterEsonval(self, ctx:EsonParser.EsonvalContext):
        pass

    # Exit a parse tree produced by EsonParser#esonval.
    def exitEsonval(self, ctx:EsonParser.EsonvalContext):
        pass


    # Enter a parse tree produced by EsonParser#expr.
    def enterExpr(self, ctx:EsonParser.ExprContext):
        pass

    # Exit a parse tree produced by EsonParser#expr.
    def exitExpr(self, ctx:EsonParser.ExprContext):
        pass


    # Enter a parse tree produced by EsonParser#tonumber.
    def enterTonumber(self, ctx:EsonParser.TonumberContext):
        pass

    # Exit a parse tree produced by EsonParser#tonumber.
    def exitTonumber(self, ctx:EsonParser.TonumberContext):
        pass


    # Enter a parse tree produced by EsonParser#tostring.
    def enterTostring(self, ctx:EsonParser.TostringContext):
        pass

    # Exit a parse tree produced by EsonParser#tostring.
    def exitTostring(self, ctx:EsonParser.TostringContext):
        pass


    # Enter a parse tree produced by EsonParser#bool.
    def enterBool(self, ctx:EsonParser.BoolContext):
        pass

    # Exit a parse tree produced by EsonParser#bool.
    def exitBool(self, ctx:EsonParser.BoolContext):
        pass


    # Enter a parse tree produced by EsonParser#null.
    def enterNull(self, ctx:EsonParser.NullContext):
        pass

    # Exit a parse tree produced by EsonParser#null.
    def exitNull(self, ctx:EsonParser.NullContext):
        pass


    # Enter a parse tree produced by EsonParser#date.
    def enterDate(self, ctx:EsonParser.DateContext):
        pass

    # Exit a parse tree produced by EsonParser#date.
    def exitDate(self, ctx:EsonParser.DateContext):
        pass


    # Enter a parse tree produced by EsonParser#time.
    def enterTime(self, ctx:EsonParser.TimeContext):
        pass

    # Exit a parse tree produced by EsonParser#time.
    def exitTime(self, ctx:EsonParser.TimeContext):
        pass


    # Enter a parse tree produced by EsonParser#datetime.
    def enterDatetime(self, ctx:EsonParser.DatetimeContext):
        pass

    # Exit a parse tree produced by EsonParser#datetime.
    def exitDatetime(self, ctx:EsonParser.DatetimeContext):
        pass


    # Enter a parse tree produced by EsonParser#list.
    def enterList(self, ctx:EsonParser.ListContext):
        pass

    # Exit a parse tree produced by EsonParser#list.
    def exitList(self, ctx:EsonParser.ListContext):
        pass


    # Enter a parse tree produced by EsonParser#dict.
    def enterDict(self, ctx:EsonParser.DictContext):
        pass

    # Exit a parse tree produced by EsonParser#dict.
    def exitDict(self, ctx:EsonParser.DictContext):
        pass


    # Enter a parse tree produced by EsonParser#keyvaluepair.
    def enterKeyvaluepair(self, ctx:EsonParser.KeyvaluepairContext):
        pass

    # Exit a parse tree produced by EsonParser#keyvaluepair.
    def exitKeyvaluepair(self, ctx:EsonParser.KeyvaluepairContext):
        pass



del EsonParser