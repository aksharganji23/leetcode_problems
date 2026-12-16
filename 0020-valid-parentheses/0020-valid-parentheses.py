class Solution(object):
    def isValid(self, s):
        stack = []
        for i in s:
            if i == "(":
                stack.append(")")
            elif i == "[":
                stack.append("]")
            elif i == "{":
                stack.append("}")
            elif len(stack) == 0 or i != stack.pop():
                return False 
        return len(stack) == 0
