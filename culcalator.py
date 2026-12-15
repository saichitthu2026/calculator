import math
import operator


def percent_of(percent, amount):                        #python မှာ Percent တွက်တာမပါဘူး 
    return amount * (percent / 100)


BINARY = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "**": math.pow,
    "pct": percent_of,
}

UNARY = {"sqrt": math.sqrt, "log": math.log10}              


class Calculator:
    def __init__(self, history):
        self.history = history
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

        if len(parts) == 2 and parts[0] in UNARY:                       # UNARY တစ်လုံး ထဲတန်ဖိုး 
            name, token = parts
            result = UNARY[name](self._number(token))

        elif len(parts) == 3 and parts[1] in BINARY:                    # BINARY တန်ဖိုးနှစ်ခု ဟာတွေအတွက် 
            left, symbol, right = parts
            first = self._number(left)
            second = self._number(right)
            result = BINARY[symbol](first, second)

        else:
            raise ValueError("Try 8 / 2 or sqrt 81. Type help for commands.")  
        if not math.isfinite(result):
            raise ValueError("Result is outside the supported range.")

        self.history.add(expression, result)
        self._answer = result
        return result


class SessionHistory:
    def __init__(self):
        self._entries = []

    def add(self, expression, result):
        self._entries.append((expression, result))

    def recent(self):
        return list(reversed(self._entries[-10:]))


def show_help():                                                   #Calculator အသုံးပြုနည်း
    print("Binary operators   + - * / % ** pct")
    print("Single-number commands   sqrt, log (base 10)")
    print("Try 15 pct 240 or sqrt 81. Use ans to reuse a result.")
    print("Other commands   history, help, quit")
def run(history):
    calculator = Calculator(history)
    print("Type help for commands.")
    while True:
        try:
            line = input("calc> ").strip()                       #Main(1)အရေးအကြီး ဆုံး 
        except (EOFError, KeyboardInterrupt):                    #EoFError input ပေးပို့တဲ့ error, KeyboardInterrupt 
            print()
            break

        command = line.lower()                                   #command စစ်တယ် 
        if command == "quit":
            break
        if not command:
            continue

        if command == "help":
            show_help()
        elif command == "history":
            entries = history.recent()
            if not entries:
                print("No calculations yet.")
            for expression, result in entries:
                print(f"{expression} = {result:.12g}")           #.12g ကဘာလဲ 
        else:
            try:
                result = calculator.calculate(line)
                print(f"= {result:.12g}")
            except ZeroDivisionError:                            #ZeroDivisionError 0 နဲ့ စားရင်ဖြစ်တဲ့ error 
                print("Cannot divide by zero.")
            except OverflowError:                                #OverflowError ans အရမ်းကြီးတာ  
                print("Result is too large.")
            except ValueError as error:                          #ValueError တန်ဖိုး အမှား                              
                print(f"Error: {error}")


if __name__ == "__main__":
    run(SessionHistory())