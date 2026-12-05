
class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        input: string s
        output: bool - t if pali
        
        '''
        s_l = []

        for c in s:
            if c.isalnum():
                s_l.append(c.lower())

        l, r = 0, len(s_l) - 1

        while r > l:
            if s_l[r] != s_l[l]:
                return False
            r -= 1
            l += 1
            
        return True
                
        
        