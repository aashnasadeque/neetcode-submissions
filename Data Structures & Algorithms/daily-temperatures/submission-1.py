class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        input: list of temps. temp[i] is temp on ith day

        output: list. result[i] is num of days after ith day that temp
        is warmer than temp[i]

        for no future warm days, result[i] is 0

        use stack. the top should be warm days. if warmer is found, 
        compute the diff and continue

        list of 0s
        stack for pairs of temp and index
        iterate through the temp list
        while stack is not empty and cur is wamrer than the top
        pop the top
        compute how many days passed
        update result
        push curr day onto stack
        return resukt 
        """

        result = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                result[stackInd] = (i - stackInd)
            stack.append([t, i])
        return result
        