class Solution:
    def calculate(self, s: str) -> int:
        stack = []                             # signed terms to add up at the end
        number, op = 0, "+"
        for ch in s + "+":                     # sentinel flushes the last number
            if ch.isdigit():
                number = number * 10 + int(ch)
            elif ch in "+-*/":
                if op == "+":
                    stack.append(number)
                elif op == "-":
                    stack.append(-number)
                elif op == "*":
                    stack.append(stack.pop() * number)
                else:
                    stack.append(int(stack.pop() / number))    # truncate toward zero
                number, op = 0, ch
        return sum(stack)