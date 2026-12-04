from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        input: array strings
        output: list of anagrams grouped together
        """
        result = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for l in word:
                count[ord(l) - ord("a")] += 1
            result[tuple(count)].append(word)
        return list(result.values())



        