class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {')': '(', ']': '[', '}': '{'}
        stack = []
        for i in s:
            if i in pairs.values():
                stack.append(i)
            if i in pairs.keys():
                stack.pop()
        if stack == []:
            return True
        else:
            return False