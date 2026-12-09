class Solution:
    def __init__(self):
        self.word_len = []

    def encode(self, strs: List[str]) -> str:
        # reset array to keep track of each word length
        self.word_len = []
        for word in strs:
            self.word_len.append(len(word))
        return ''.join(strs)

    def decode(self, s: str) -> List[str]:
        decoded_arr = []
        idx = 0
        for wl in self.word_len:
            decoded_arr.append(s[idx:idx + wl])
            idx += wl
        return decoded_arr
