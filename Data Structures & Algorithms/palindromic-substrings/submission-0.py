class Solution:
    def countSubstrings(self, s: str) -> int:
        N = len(s)
        # count all the palindrom starting from index l, r
        def helper(l, r) -> int:
            nonlocal s, N
            ct = 0
            while l >= 0 and r < N and s[l] == s[r]:
                l-=1
                r+=1
                ct += 1
            return ct
        ct = 0
        for i in range(N):
            ct += (helper(i, i) + helper(i-1,i))
        return ct