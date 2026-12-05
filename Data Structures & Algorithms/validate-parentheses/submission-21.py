class Solution:
    def isValid(self, s: str) -> bool:
        """
        input: str of brackets
        output: bool 
        s = "([{}])"
        true 
        s = [] 
        """

        pairs = { ")" : "(", "]" : "[", "}" : "{" }
        stack = []

        for ch in s:
            if ch in pairs:
                if stack and pairs[ch] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(ch)
        return True if not stack else False
            


        