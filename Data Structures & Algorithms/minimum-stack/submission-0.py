class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []   

    def push(self, val: int) -> None:
        #check is stack pointer is at the end of file - stack overflow
        self.stack.append(val)

        if not self.minStack:
            self.minStack.append(val)
        else: 
            current_min = self.minStack[-1]
            new_min = min(val, current_min)
            self.minStack.append(new_min)
        
    def pop(self) -> None:
        #check is stack pointer is at the end of file - stack overflow
        self.stack.pop()
        self.minStack.pop()
        

    def top(self) -> int:
        #check the last-accessed item in stack - think you use stack[-1]?
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minStack[-1]
        
