class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # store the min cost to reach ith stairs
        dp = [0] * (len(cost) + 1)
        # first two floor is just min cost between the two (base case), since we can either start at 0th floor and pay cost[0] or start at 1th floor and pay cost[1]
        for i in range(2, len(cost) + 1):
            # at the ith stairs, we either pay at cost at stair ith - 1 and climb 1 stair or pay cost at stair ith - 2 and climb 2 levels stair
            dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])
        return dp[-1]
