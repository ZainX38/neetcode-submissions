class Solution:
    def isValid(self, s: str) -> bool:
        # Keywords:
        # - "Open brackets are closed in the correct order" --> brackets opened most
        # recently, must be closed first --> LIFO --> stack
        # - "Same type" or "matching pairs" --> match pairs: 
        # a dict from closing to open brackets


        # Algorithm: 
        # - if opening, add to stack
        # - if closing, check if in dict, and remove opening from stack
        # - as it's checking the most recently used one (stack), remove from top
        # - if the end of list, the stack is empty, return true

        closeToOpen = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        stack = []

        for e in s:
            # item is an opning bracket
            if e not in closeToOpen:
                stack.append(e)

            # item is a closing bracket
            else:
                if stack and stack[-1] == closeToOpen[e]:
                    stack.pop()

                else:
                    return False

        
        return len(stack) == 0


            
