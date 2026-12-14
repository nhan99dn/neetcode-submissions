class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp=[[float('inf')] * (amount+1) for i in range(len(coins)+1)]
        # set the first column, first row as 0
        for i in range(len(coins) + 1):
            dp[i][0] = 0
        coins.sort(key=lambda x: -x)
        for i in range(1, len(coins)+1):
            for j in range(1, amount+1):
                if j-coins[i-1]< 0:
                    dp[i][j] = dp[i-1][j]
                else:
                    dp[i][j] = min(dp[i][j-coins[i-1]] + 1, dp[i-1][j])
        for row in dp:
            print(row)
        return dp[-1][-1] if dp[-1][-1] != float('inf') else -1
                    



