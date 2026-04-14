class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_to_close = {"(": ")", "{": "}", "[": "]"}
        for char in s:
            if char in open_to_close:
                stack.append(char)
                continue

            if not stack:
                return False
            open_bracket = stack.pop()

            if char != open_to_close[open_bracket]:
                return False

        return not stack
