class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for tok in tokens:
            if tok in ['+', "*", '-', '/']:
                if tok == '+':
                    stack.append(stack.pop() + stack.pop())
                elif tok == '*':
                    stack.append(stack.pop() * stack.pop())
                elif tok == '-':
                    value1 = stack.pop()
                    value2 = stack.pop()
                    stack.append(value2 - value1)
                else:
                    value1 = stack.pop()
                    value2 = stack.pop()
                    stack.append(int(value2 / value1))
            else:
                stack.append(int(tok))

            

        
        return stack[-1]

        