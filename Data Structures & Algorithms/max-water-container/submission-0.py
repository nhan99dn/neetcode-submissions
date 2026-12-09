class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i , j = 0 , len(heights) - 1
        maxArea = float('-inf')
        while i < j:
            maxArea = max(maxArea, min(heights[i], heights[j]) * (j - i))
            if heights[i] <= heights[j]:
                i += 1
            else:
                j -= 1
        return maxArea