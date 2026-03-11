#!/usr/bin/env python3
"""Math expression evaluator — infix parser with operator precedence."""
import sys, math, re
def tokenize(expr):
    return re.findall(r'\d+\.?\d*|[+\-*/^()%]|sqrt|sin|cos|tan|log|pi|e', expr.lower())
def parse(tokens):
    pos = [0]
    def peek(): return tokens[pos[0]] if pos[0] < len(tokens) else None
    def consume(): t = tokens[pos[0]]; pos[0] += 1; return t
    def expr(): return add_sub()
    def add_sub():
        left = mul_div()
        while peek() in ('+', '-'):
            op = consume(); right = mul_div()
            left = left + right if op == '+' else left - right
        return left
    def mul_div():
        left = power()
        while peek() in ('*', '/', '%'):
            op = consume(); right = power()
            if op == '*': left *= right
            elif op == '/': left /= right
            else: left %= right
        return left
    def power():
        left = unary()
        if peek() == '^': consume(); left = left ** power()
        return left
    def unary():
        if peek() == '-': consume(); return -unary()
        return atom()
    def atom():
        t = peek()
        if t == '(': consume(); v = expr(); consume(); return v
        if t in ('sqrt','sin','cos','tan','log'):
            consume(); consume(); v = expr(); consume()
            return getattr(math, t)(v)
        if t == 'pi': consume(); return math.pi
        if t == 'e': consume(); return math.e
        consume(); return float(t)
    return expr()
if __name__ == "__main__":
    expr = " ".join(sys.argv[1:]) or "2 * (3 + 4) ^ 2 - sqrt(16)"
    tokens = tokenize(expr)
    result = parse(tokens)
    print(f"{expr} = {result}")
