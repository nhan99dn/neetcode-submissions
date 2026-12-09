from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sCounter, tCounter = Counter(s), Counter(t)
        if len(sCounter) != len(tCounter):
            return False
        for k,v in sCounter.items():
            if k not in tCounter:
                return False
            if v != tCounter[k]:
                return False
        return True