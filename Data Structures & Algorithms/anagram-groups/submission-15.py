class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        input: list - strs
        output: list - anagrams grouped

        """

        result = defaultdict(list)
        

        for word in strs:
            count = [0] * 26
            for i in word:
                count[ord(i) - ord("a")] += 1
            result[tuple(count)].append(word)
               
        return list(result.values())









        