class MinStack:
    '''
    The main purpose of this problem is to find getMin() in O(1) time complexity.
    It's not needed to make a stack from scratch (which can be done with arrays or
    linked lists), so you can just use built in functions. It's mostly about getMn()
    '''

    def __init__(self):
        self.stack = []     # stack
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        # Define new minimum
        if self.minStack:
            newMin = min(val, self.minStack[-1])
            self.minStack.append(newMin)
        else:
            self.minStack.append(val)


    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1] 

    def getMin(self) -> int:
        # Whenever a value is added at the stack, keep a record of the smallest value
        # To do this, we can have another stack which keeps a track of the minimum
        # value at that point, so every time getMin() is called, the top value of that
        # stack is returned

        return self.minStack[-1]


        
