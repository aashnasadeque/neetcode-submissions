class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        '''
        input: 2 strings - ransomNote and magazine
        output: bool - T if ransomeNote can be constructed by mag

        ransomNote = "aa", magazine = "aab"
        true
        '''

        # count = {a : 2}
        countR, countM = {}, {}

        for char in ransomNote:
            countR[char] = 1 + countR.get(char, 0)
        for ch in magazine:
            countM[ch] = 1 + countM.get(ch, 0)
        print(countM, countR)
        
        for c in countR:
            if c not in countM or countM[c] < countR[c]:
                return False

        return True
        

       