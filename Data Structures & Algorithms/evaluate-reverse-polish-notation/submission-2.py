class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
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

        