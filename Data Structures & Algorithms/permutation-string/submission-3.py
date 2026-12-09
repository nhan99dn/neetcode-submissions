from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        windowLen = len(s1)
        counter = Counter(s2[:windowLen])
        targetC = Counter(s1)
        print(counter, targetC)
        for i in range(0, len(s2) - windowLen + 1):
            if i > 0:
                counter[s2[i - 1]] -= 1
                counter[s2[i + windowLen - 1]] += 1
            # compares two counter

            match = True
            for ch, count in counter.items():
                if targetC[ch] != count:
                    match = False
                    break
            if match:
                return True
        return False

                    
                

        