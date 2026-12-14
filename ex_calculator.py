import math
import operator

def percent_of(percent,amount):
    return amount * (percent/100)

BINARY={
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "**": math.pow,
    "pct": percent_of,
}
UNAY={"sqrt": math.sqrt,"log": math.log10}   #need operation 

class  Calculator:
    def __init__(self,history):
        self.history=history
        entries = history.recent()
        self._answer = entries[0][1] if entries else None

    def _number(self, token):
        if token == "ans":
            if self._answer is None:
                raise ValueError("Make a calculation before using ans.")
            return self._answer

        value = float(token)
        if not math.isfinite(value):
            raise ValueError("Enter a finite number.")
        return value 

    def calculate(self, expression):
        parts = expression.lower().split()
        if len(parts)==2 and parts[0] in BINARY:
            name, token = parts
            result= UNARY[name](self.number(token))
        elif len(parts)==3 and parts[1] in BINARY:
            left,symbol,right= parts
            first = self._number(left)
            second = self._namber(right)
            result = BINARY[symbol](first,second)
        else:
            raise ValueError("Try 8 / 2 or sqrt 81. Type help for commands.")

        if not math.isfinite(result):
            raise ValueError("Result is outside the supported range ")
        self.history.add(expression, result)
        self._answer = result 
        return result