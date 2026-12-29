class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        '''
        - Loop through tokens
        - If item is number, add to stack
        - But if operator, then do the operation with items in the stack
        - Save result into stack

        Time complexity: aim for O(n) due to constraint, which is the result for this
        algorithm as we loop through every item
        Space complexity: O(n) as in the worst case, it's a lot of numbers followed by
        a lot of operators e.g. (["1","2","3","4","+","+","+"])
        '''

        stack = []
        ops = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a / b),    # truncate down
        }

        for token in tokens:
            # If the token is an operator, then remove them from stack and do operation
            if token in ops:
                b = stack.pop()
                a = stack.pop()

                res = ops[token](a, b)  # conventional way of calling a lambda function
                stack.append(res)

            # If token is an operand, then just add into stack
            else:
                stack.append(int(token))

        # At the end, the remaining value is the result
        return stack[-1]

        