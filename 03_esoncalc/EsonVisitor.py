# Generated from Eson.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .EsonParser import EsonParser
else:
    from EsonParser import EsonParser

# This class defines a complete generic visitor for a parse tree produced by EsonParser.

class EsonVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by EsonParser#eson.
    def visitEson(self, ctx:EsonParser.EsonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#esonval.
    def visitEsonval(self, ctx:EsonParser.EsonvalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#expr.
    def visitExpr(self, ctx:EsonParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#tonumber.
    def visitTonumber(self, ctx:EsonParser.TonumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#tostring.
    def visitTostring(self, ctx:EsonParser.TostringContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#bool.
    def visitBool(self, ctx:EsonParser.BoolContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#null.
    def visitNull(self, ctx:EsonParser.NullContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#date.
    def visitDate(self, ctx:EsonParser.DateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#time.
    def visitTime(self, ctx:EsonParser.TimeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#datetime.
    def visitDatetime(self, ctx:EsonParser.DatetimeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#list.
    def visitList(self, ctx:EsonParser.ListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#dict.
    def visitDict(self, ctx:EsonParser.DictContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by EsonParser#keyvaluepair.
    def visitKeyvaluepair(self, ctx:EsonParser.KeyvaluepairContext):
        return self.visitChildren(ctx)



del EsonParser