"""going from right to left, record high_so_far and low_so_far, and calculate the diff as we goes.

[10,1,5,6,7,1]

O(n)

"""




class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0
        if len(prices) == 0:
            return max(prices[1] - prices[0] , 0)
        N = len(prices)
        high = prices[N-1]
        profit = 0
        i = N - 2
        while i >= 0:
            profit = max(profit, high-prices[i])
            if prices[i] >= high:
                high = prices[i]
            i -= 1
        return profit

