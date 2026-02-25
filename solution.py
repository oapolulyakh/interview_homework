from my_stack import Stack

class Solution:
    def __init__(self, brackets):
        self.brackets = brackets
        self.stack = Stack()

    def check_correct_brackets(self):
        pairs= {'(':')', '[':']', '{':'}'}
        for char in self.brackets:
            if char in pairs.keys():
                self.stack.push(char)
            else:
                if char != pairs.get(self.stack.peek()):
                    return "Несбалансированно"
                self.stack.pop()
        return "Сбалансированно" if self.stack.size() == 0 else "Несбалансированно"


