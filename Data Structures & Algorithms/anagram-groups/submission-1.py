from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # encode an word into its anagram footprint
        def encode(word: str) -> tuple:
            counter = [0] * 26
            for ch in word:
                idx = ord(ch) % 97
                counter[idx] += 1
            return tuple(counter)
            
        
        anagramMapper = defaultdict(list)
        for word in strs:
            k = encode(word)
            anagramMapper[k].append(word)
        return anagramMapper.values()
