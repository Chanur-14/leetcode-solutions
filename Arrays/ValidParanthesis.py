#Leetcode no : 20 Valid Paranthesis
#Topic : Arrays
#Approach : Stack
#Time : O(n)
#space:O(n)
#difficulty : easy

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        for char in s:
            if char in '({[':
                stack.append(char)
            elif char in ')}]':
                if not stack:
                    return False
                if stack[-1] != pairs[char]:
                    return False
                stack.pop()
        return len(stack) == 0
