class Solution:
    def longestPalindrome(self, s: str) -> str:
        N = len(s)
        def branchAndCount(l, r):
            nonlocal s, N
            # given index l, r branch out left and right and return the number new [l, r] that form longest palindrom
            while l - 1 >= 0 and r + 1 < N and s[l-1] == s[r+1]:
                l-=1
                r+=1
            return [l,r]
        maxSize, res = float('-inf'), ""
        for i in range(N):
            l, r = branchAndCount(i, i)
            if r-l+1 > maxSize:
                maxSize = r-l+1
                res = s[l:r+1]
            if i > 0 and s[i] == s[i-1]:
                l, r = branchAndCount(i-1,i)
                if r-l+1 > maxSize:
                    maxSize = r-l+1
                    res = s[l:r+1]
        return res