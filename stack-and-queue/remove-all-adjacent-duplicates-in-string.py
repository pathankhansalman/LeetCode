class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for char in s:
            if not stack:
                stack.append(char)
            elif char == stack[-1]:
                stack = stack[:-1]
            else:
                stack.append(char)
        return ''.join(stack)
