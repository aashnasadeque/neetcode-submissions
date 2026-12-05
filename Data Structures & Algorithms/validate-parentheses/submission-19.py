class Solution:
    def isValid(self, s: str) -> bool:
        """
        input: str of brackets
        output: bool 
        s = "([{}])"
        true 
        s = ["["] 
        """
        if len(s) == 1:
            return False

        brackets = { ")" : "(", "]" : "[", "}" : "{" }
        stack = []

        for char in s:
            if char in brackets:
                if stack and stack[-1] == brackets[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
                
        return True if not stack else False
                

      
        
            

            

        

