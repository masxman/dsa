# Program 3: Stack ADT (Fixed-Capacity) and Applications


class Stack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.top = -1

    def isEmpty(self):
        return self.top == -1

    def isFull(self):
        return self.top == self.capacity - 1

    def push(self, item):
        if self.isFull():
            print(f"push {item} -> Stack overflow")
            return
        self.top += 1
        self.data[self.top] = item

    def pop(self):
        if self.isEmpty():
            print("pop -> Stack underflow")
            return None
        item = self.data[self.top]
        self.data[self.top] = None
        self.top -= 1
        return item

    def peek(self):
        if self.isEmpty():
            print("peek -> Stack is empty")
            return None
        return self.data[self.top]


def isBalanced(expr):
    s = Stack(len(expr))
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in expr:
        if ch in "([{":
            s.push(ch)
        elif ch in ")]}":
            if s.isEmpty() or s.pop() != pairs[ch]:
                return False

    return s.isEmpty()


def evaluatePostfix(expr):
    tokens = expr.split()
    s = Stack(len(tokens))

    for t in tokens:
        if t in ("+", "-", "*", "/", "^"):
            if s.isEmpty():
                return "error: missing operand"
            b = s.pop()
            if s.isEmpty():
                return "error: missing operand"
            a = s.pop()

            if t == "+":
                s.push(a + b)
            elif t == "-":
                s.push(a - b)
            elif t == "*":
                s.push(a * b)
            elif t == "/":
                if b == 0:
                    return "error: division by zero"
                s.push(a / b)
            elif t == "^":
                s.push(a ** b)
        else:
            s.push(int(t))

    if s.isEmpty():
        return "error: empty expression"
    result = s.pop()
    if not s.isEmpty():
        return "error: too many operands"
    return result


# --- Driver / User Input Section ---
if __name__ == "__main__":
    # 1. Test Stack Operations
    cap = int(input("Enter stack capacity: "))
    s = Stack(cap)
    for i in range(cap):
        s.push(int(input("Push number: ")))

    print("Full?", s.isFull())
    print("Top (peek):", s.peek())
    print("Popped:", s.pop())
    print("Empty?", s.isEmpty())

    # 2. Test Parenthesis Matching
    expr = input("\nEnter bracket expression: ")
    print("Balanced:", isBalanced(expr))

    # 3. Test Postfix Evaluation
    pf = input("\nEnter postfix (space-separated): ")
    print("Result:", evaluatePostfix(pf))
