class MinStack:

    def __init__(self):
        self.stack = []
        self.min = None
        

    def push(self, val: int) -> None:
        if self.min == None or val < self.min:
            self.min = val
        self.stack.append((val, self.min))
        

    def pop(self) -> None:
        popped_val = self.stack.pop()
        if len(self.stack) == 0:
            self.min = None
            return
        self.min = self.stack[-1][1]
        

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.min

        
