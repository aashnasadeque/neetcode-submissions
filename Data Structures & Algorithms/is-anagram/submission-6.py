from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        input: 2 strings
        output: bool if theyre anagrams
        """

        if len(s) != len(t):
            return False

        countS, countT = defaultdict(int), defaultdict(int)

        for i in range(len(s)):
            countS[s[i]] += 1
            countT[t[i]] += 1

        if countT == countS:
            return True
        else:
            return False




