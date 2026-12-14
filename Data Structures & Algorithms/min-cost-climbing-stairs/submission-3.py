class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # store the min cost to reach ith stairs
        prev1, prev2, cur= 0, 0, 0
        # first two floor is just min cost between the two (base case), since we can either start at 0th floor and pay cost[0] or start at 1th floor and pay cost[1]
        for i in range(2, len(cost) + 1):
            # at the ith stairs, we either pay at cost at stair ith - 1 and climb 1 stair or pay cost at stair ith - 2 and climb 2 levels stair
            cur = min(prev1 + cost[i-1], prev2 + cost[i-2])
            prev2, prev1 = prev1, cur
        return cur
