class Solution:
    def trap(self, height: List[int]) -> int:
        highestLeft, highestRight = [0] * len(height), [0] * len(height)
        maxLeft = height[0]
        for i in range(len(height)):
            if height[i] < maxLeft:
                highestLeft[i] = maxLeft
            else:
                maxLeft = height[i]
        maxRight = height[len(height) - 1]
        for i in range(len(height) - 1, -1, -1):
            if height[i] < maxRight:
                highestRight[i] = maxRight
            else:
                maxRight = height[i]
        print(highestLeft)
        print(highestRight)
        rainAccum = 0
        for i in range(len(height)):
            rainAccum += max(min(highestLeft[i], highestRight[i]) - height[i], 0)
        return rainAccum


