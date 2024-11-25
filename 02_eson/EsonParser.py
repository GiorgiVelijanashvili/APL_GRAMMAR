# Generated from Eson.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,20,98,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,1,0,1,0,1,0,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,1,37,8,1,1,2,1,2,3,2,41,8,2,1,3,
        1,3,1,3,3,3,46,8,3,1,4,1,4,1,5,1,5,1,6,1,6,1,7,1,7,1,8,1,8,1,9,1,
        9,1,9,1,9,5,9,62,8,9,10,9,12,9,65,9,9,1,9,1,9,3,9,69,8,9,1,9,1,9,
        1,9,1,9,3,9,75,8,9,1,10,1,10,1,10,1,10,5,10,81,8,10,10,10,12,10,
        84,9,10,1,10,3,10,87,8,10,1,10,1,10,1,10,3,10,92,8,10,1,11,1,11,
        1,11,1,11,1,11,0,0,12,0,2,4,6,8,10,12,14,16,18,20,22,0,1,2,0,12,
        12,20,20,102,0,24,1,0,0,0,2,36,1,0,0,0,4,40,1,0,0,0,6,45,1,0,0,0,
        8,47,1,0,0,0,10,49,1,0,0,0,12,51,1,0,0,0,14,53,1,0,0,0,16,55,1,0,
        0,0,18,74,1,0,0,0,20,91,1,0,0,0,22,93,1,0,0,0,24,25,3,2,1,0,25,26,
        5,0,0,1,26,1,1,0,0,0,27,37,3,18,9,0,28,37,3,20,10,0,29,37,3,4,2,
        0,30,37,3,6,3,0,31,37,3,12,6,0,32,37,3,14,7,0,33,37,3,16,8,0,34,
        37,3,8,4,0,35,37,3,10,5,0,36,27,1,0,0,0,36,28,1,0,0,0,36,29,1,0,
        0,0,36,30,1,0,0,0,36,31,1,0,0,0,36,32,1,0,0,0,36,33,1,0,0,0,36,34,
        1,0,0,0,36,35,1,0,0,0,37,3,1,0,0,0,38,41,5,9,0,0,39,41,5,10,0,0,
        40,38,1,0,0,0,40,39,1,0,0,0,41,5,1,0,0,0,42,46,5,11,0,0,43,46,5,
        20,0,0,44,46,5,12,0,0,45,42,1,0,0,0,45,43,1,0,0,0,45,44,1,0,0,0,
        46,7,1,0,0,0,47,48,5,18,0,0,48,9,1,0,0,0,49,50,5,19,0,0,50,11,1,
        0,0,0,51,52,5,13,0,0,52,13,1,0,0,0,53,54,5,14,0,0,54,15,1,0,0,0,
        55,56,5,15,0,0,56,17,1,0,0,0,57,63,5,1,0,0,58,59,3,2,1,0,59,60,5,
        2,0,0,60,62,1,0,0,0,61,58,1,0,0,0,62,65,1,0,0,0,63,61,1,0,0,0,63,
        64,1,0,0,0,64,66,1,0,0,0,65,63,1,0,0,0,66,68,3,2,1,0,67,69,5,2,0,
        0,68,67,1,0,0,0,68,69,1,0,0,0,69,70,1,0,0,0,70,71,5,3,0,0,71,75,
        1,0,0,0,72,73,5,1,0,0,73,75,5,3,0,0,74,57,1,0,0,0,74,72,1,0,0,0,
        75,19,1,0,0,0,76,82,5,4,0,0,77,78,3,22,11,0,78,79,5,2,0,0,79,81,
        1,0,0,0,80,77,1,0,0,0,81,84,1,0,0,0,82,80,1,0,0,0,82,83,1,0,0,0,
        83,86,1,0,0,0,84,82,1,0,0,0,85,87,3,22,11,0,86,85,1,0,0,0,86,87,
        1,0,0,0,87,88,1,0,0,0,88,92,5,5,0,0,89,90,5,4,0,0,90,92,5,5,0,0,
        91,76,1,0,0,0,91,89,1,0,0,0,92,21,1,0,0,0,93,94,7,0,0,0,94,95,5,
        6,0,0,95,96,3,2,1,0,96,23,1,0,0,0,9,36,40,45,63,68,74,82,86,91
    ]

class EsonParser ( Parser ):

    grammarFileName = "Eson.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'['", "','", "']'", "'{'", "'}'", "'='", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "'null'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "SPACE", "COMEMNT", 
                      "INTEGER", "FLOAT", "CHAR", "STRING", "DATE", "TIME", 
                      "DATETIME", "DURATION", "DURATIONSUF", "BOOLEAN", 
                      "NULL", "SYMBOL" ]

    RULE_eson = 0
    RULE_esonval = 1
    RULE_tonumber = 2
    RULE_tostring = 3
    RULE_bool = 4
    RULE_null = 5
    RULE_date = 6
    RULE_time = 7
    RULE_datetime = 8
    RULE_list = 9
    RULE_dict = 10
    RULE_keyvaluepair = 11

    ruleNames =  [ "eson", "esonval", "tonumber", "tostring", "bool", "null", 
                   "date", "time", "datetime", "list", "dict", "keyvaluepair" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    SPACE=7
    COMEMNT=8
    INTEGER=9
    FLOAT=10
    CHAR=11
    STRING=12
    DATE=13
    TIME=14
    DATETIME=15
    DURATION=16
    DURATIONSUF=17
    BOOLEAN=18
    NULL=19
    SYMBOL=20

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class EsonContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def esonval(self):
            return self.getTypedRuleContext(EsonParser.EsonvalContext,0)


        def EOF(self):
            return self.getToken(EsonParser.EOF, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_eson

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEson" ):
                listener.enterEson(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEson" ):
                listener.exitEson(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEson" ):
                return visitor.visitEson(self)
            else:
                return visitor.visitChildren(self)




    def eson(self):

        localctx = EsonParser.EsonContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_eson)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 24
            self.esonval()
            self.state = 25
            self.match(EsonParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EsonvalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def list_(self):
            return self.getTypedRuleContext(EsonParser.ListContext,0)


        def dict_(self):
            return self.getTypedRuleContext(EsonParser.DictContext,0)


        def tonumber(self):
            return self.getTypedRuleContext(EsonParser.TonumberContext,0)


        def tostring(self):
            return self.getTypedRuleContext(EsonParser.TostringContext,0)


        def date(self):
            return self.getTypedRuleContext(EsonParser.DateContext,0)


        def time(self):
            return self.getTypedRuleContext(EsonParser.TimeContext,0)


        def datetime(self):
            return self.getTypedRuleContext(EsonParser.DatetimeContext,0)


        def bool_(self):
            return self.getTypedRuleContext(EsonParser.BoolContext,0)


        def null(self):
            return self.getTypedRuleContext(EsonParser.NullContext,0)


        def getRuleIndex(self):
            return EsonParser.RULE_esonval

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEsonval" ):
                listener.enterEsonval(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEsonval" ):
                listener.exitEsonval(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEsonval" ):
                return visitor.visitEsonval(self)
            else:
                return visitor.visitChildren(self)




    def esonval(self):

        localctx = EsonParser.EsonvalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_esonval)
        try:
            self.state = 36
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 27
                self.list_()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 28
                self.dict_()
                pass
            elif token in [9, 10]:
                self.enterOuterAlt(localctx, 3)
                self.state = 29
                self.tonumber()
                pass
            elif token in [11, 12, 20]:
                self.enterOuterAlt(localctx, 4)
                self.state = 30
                self.tostring()
                pass
            elif token in [13]:
                self.enterOuterAlt(localctx, 5)
                self.state = 31
                self.date()
                pass
            elif token in [14]:
                self.enterOuterAlt(localctx, 6)
                self.state = 32
                self.time()
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 7)
                self.state = 33
                self.datetime()
                pass
            elif token in [18]:
                self.enterOuterAlt(localctx, 8)
                self.state = 34
                self.bool_()
                pass
            elif token in [19]:
                self.enterOuterAlt(localctx, 9)
                self.state = 35
                self.null()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TonumberContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.val = None # Token

        def INTEGER(self):
            return self.getToken(EsonParser.INTEGER, 0)

        def FLOAT(self):
            return self.getToken(EsonParser.FLOAT, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_tonumber

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTonumber" ):
                listener.enterTonumber(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTonumber" ):
                listener.exitTonumber(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTonumber" ):
                return visitor.visitTonumber(self)
            else:
                return visitor.visitChildren(self)




    def tonumber(self):

        localctx = EsonParser.TonumberContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_tonumber)
        try:
            self.state = 40
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9]:
                self.enterOuterAlt(localctx, 1)
                self.state = 38
                localctx.val = self.match(EsonParser.INTEGER)
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 2)
                self.state = 39
                localctx.val = self.match(EsonParser.FLOAT)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TostringContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.val = None # Token

        def CHAR(self):
            return self.getToken(EsonParser.CHAR, 0)

        def SYMBOL(self):
            return self.getToken(EsonParser.SYMBOL, 0)

        def STRING(self):
            return self.getToken(EsonParser.STRING, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_tostring

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTostring" ):
                listener.enterTostring(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTostring" ):
                listener.exitTostring(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTostring" ):
                return visitor.visitTostring(self)
            else:
                return visitor.visitChildren(self)




    def tostring(self):

        localctx = EsonParser.TostringContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_tostring)
        try:
            self.state = 45
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [11]:
                self.enterOuterAlt(localctx, 1)
                self.state = 42
                localctx.val = self.match(EsonParser.CHAR)
                pass
            elif token in [20]:
                self.enterOuterAlt(localctx, 2)
                self.state = 43
                localctx.val = self.match(EsonParser.SYMBOL)
                pass
            elif token in [12]:
                self.enterOuterAlt(localctx, 3)
                self.state = 44
                localctx.val = self.match(EsonParser.STRING)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BoolContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.val = None # Token

        def BOOLEAN(self):
            return self.getToken(EsonParser.BOOLEAN, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_bool

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBool" ):
                listener.enterBool(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBool" ):
                listener.exitBool(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBool" ):
                return visitor.visitBool(self)
            else:
                return visitor.visitChildren(self)




    def bool_(self):

        localctx = EsonParser.BoolContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_bool)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 47
            localctx.val = self.match(EsonParser.BOOLEAN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NullContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.val = None # Token

        def NULL(self):
            return self.getToken(EsonParser.NULL, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_null

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNull" ):
                listener.enterNull(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNull" ):
                listener.exitNull(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNull" ):
                return visitor.visitNull(self)
            else:
                return visitor.visitChildren(self)




    def null(self):

        localctx = EsonParser.NullContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_null)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 49
            localctx.val = self.match(EsonParser.NULL)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DateContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.val = None # Token

        def DATE(self):
            return self.getToken(EsonParser.DATE, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_date

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDate" ):
                listener.enterDate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDate" ):
                listener.exitDate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDate" ):
                return visitor.visitDate(self)
            else:
                return visitor.visitChildren(self)




    def date(self):

        localctx = EsonParser.DateContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_date)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 51
            localctx.val = self.match(EsonParser.DATE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TimeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.val = None # Token

        def TIME(self):
            return self.getToken(EsonParser.TIME, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_time

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTime" ):
                listener.enterTime(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTime" ):
                listener.exitTime(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTime" ):
                return visitor.visitTime(self)
            else:
                return visitor.visitChildren(self)




    def time(self):

        localctx = EsonParser.TimeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_time)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 53
            localctx.val = self.match(EsonParser.TIME)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DatetimeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.val = None # Token

        def DATETIME(self):
            return self.getToken(EsonParser.DATETIME, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_datetime

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDatetime" ):
                listener.enterDatetime(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDatetime" ):
                listener.exitDatetime(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDatetime" ):
                return visitor.visitDatetime(self)
            else:
                return visitor.visitChildren(self)




    def datetime(self):

        localctx = EsonParser.DatetimeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_datetime)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 55
            localctx.val = self.match(EsonParser.DATETIME)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def esonval(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EsonParser.EsonvalContext)
            else:
                return self.getTypedRuleContext(EsonParser.EsonvalContext,i)


        def getRuleIndex(self):
            return EsonParser.RULE_list

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterList" ):
                listener.enterList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitList" ):
                listener.exitList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitList" ):
                return visitor.visitList(self)
            else:
                return visitor.visitChildren(self)




    def list_(self):

        localctx = EsonParser.ListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_list)
        self._la = 0 # Token type
        try:
            self.state = 74
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 57
                self.match(EsonParser.T__0)
                self.state = 63
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,3,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 58
                        self.esonval()
                        self.state = 59
                        self.match(EsonParser.T__1) 
                    self.state = 65
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,3,self._ctx)

                self.state = 66
                self.esonval()
                self.state = 68
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==2:
                    self.state = 67
                    self.match(EsonParser.T__1)


                self.state = 70
                self.match(EsonParser.T__2)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 72
                self.match(EsonParser.T__0)
                self.state = 73
                self.match(EsonParser.T__2)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DictContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def keyvaluepair(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(EsonParser.KeyvaluepairContext)
            else:
                return self.getTypedRuleContext(EsonParser.KeyvaluepairContext,i)


        def getRuleIndex(self):
            return EsonParser.RULE_dict

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDict" ):
                listener.enterDict(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDict" ):
                listener.exitDict(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDict" ):
                return visitor.visitDict(self)
            else:
                return visitor.visitChildren(self)




    def dict_(self):

        localctx = EsonParser.DictContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_dict)
        self._la = 0 # Token type
        try:
            self.state = 91
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 76
                self.match(EsonParser.T__3)
                self.state = 82
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 77
                        self.keyvaluepair()
                        self.state = 78
                        self.match(EsonParser.T__1) 
                    self.state = 84
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

                self.state = 86
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==12 or _la==20:
                    self.state = 85
                    self.keyvaluepair()


                self.state = 88
                self.match(EsonParser.T__4)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 89
                self.match(EsonParser.T__3)
                self.state = 90
                self.match(EsonParser.T__4)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class KeyvaluepairContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.key = None # Token
            self.val = None # EsonvalContext

        def esonval(self):
            return self.getTypedRuleContext(EsonParser.EsonvalContext,0)


        def SYMBOL(self):
            return self.getToken(EsonParser.SYMBOL, 0)

        def STRING(self):
            return self.getToken(EsonParser.STRING, 0)

        def getRuleIndex(self):
            return EsonParser.RULE_keyvaluepair

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterKeyvaluepair" ):
                listener.enterKeyvaluepair(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitKeyvaluepair" ):
                listener.exitKeyvaluepair(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitKeyvaluepair" ):
                return visitor.visitKeyvaluepair(self)
            else:
                return visitor.visitChildren(self)




    def keyvaluepair(self):

        localctx = EsonParser.KeyvaluepairContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_keyvaluepair)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 93
            localctx.key = self._input.LT(1)
            _la = self._input.LA(1)
            if not(_la==12 or _la==20):
                localctx.key = self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 94
            self.match(EsonParser.T__5)
            self.state = 95
            localctx.val = self.esonval()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





