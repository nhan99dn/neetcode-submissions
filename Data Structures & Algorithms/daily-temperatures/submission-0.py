class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for ind, temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                # pop from stack and calculate the day index
                curInd, _ = stack.pop()
                res[curInd] = ind - curInd
            stack.append((ind, temp))
        return res
            