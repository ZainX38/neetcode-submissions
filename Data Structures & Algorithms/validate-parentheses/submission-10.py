class Solution:
    def isValid(self, s: str) -> bool:
        match = {
            ")": "(",
            "]": "[",
            "}": "{"
        }
        stack = []

        for c in s:
            if c not in match:
                stack.append(c)

            else:
                if stack and stack[-1] == match[c]:
                    stack.pop()

                else:
                    return False

        return len(stack) == 0