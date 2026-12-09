from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        keep highest counter of character from each substring
        when the length of current (l, r) substring violates maximum k replacement, meaning current length - highest counter of character > k, we remove occurences of character i from the counter and increment i
        """
        counter = defaultdict(int)
        l = 0
        res = 0
        maxO = 0
        for r in range(len(s)):
            counter[s[r]] += 1
            maxO = max(maxO, counter[s[r]])
            currLen = r - l + 1
            while currLen - maxO > k:
                counter[s[l]] -= 1
                l+=1
                currLen = r - l + 1
            res = max(res, currLen)
        return res

        