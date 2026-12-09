from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_count = defaultdict(list)
        for word in strs:
            tally = [0] * 26
            for ch in word:
                idx = ord(ch) % ord('a')
                tally[idx] += 1
            tally_tuple = tuple(tally)
            group_count[tally_tuple].append(word)
        return [group for group in group_count.values()]