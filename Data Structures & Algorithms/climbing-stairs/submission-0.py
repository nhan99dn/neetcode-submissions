class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2

        prev2, prev1, ans = 1, 2, 0
        for i in range(3, n+1):
            ans = prev1 + prev2
            prev2, prev1 = prev1, ans
        return ans