class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = {"(", "{", "["}
        stack = []

        for char in s:
            if char in open_brackets:
                stack.append(char)
                continue

            if not stack:
                return False
            open = stack.pop()

            if open == "(" and char == ")":
                continue
            if open == "{" and char == "}":
                continue
            if open == "[" and char == "]":
                continue

            return False

        if stack:
            return False
        else:
            return True
