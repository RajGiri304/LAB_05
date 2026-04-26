class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        return self.stack.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def display(self):
        return self.stack


# ---- Sample Usage ----
s = Stack()

s.push(10)
s.push(20)
s.push(30)

print("Stack after pushing elements:")
print(s.display())

print("Top element:", s.peek())

print("Popped element:", s.pop())

print("Stack after popping:")
print(s.display())