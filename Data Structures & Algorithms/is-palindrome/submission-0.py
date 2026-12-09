class Solution:
    def isPalindrome(self, s: str) -> bool:
        filterS = []
        for ch in s:
            if ch.isalnum():
                filterS.append(ch.lower())
        filterS = "".join(filterS)
        print(filterS)
        for i in range(len(filterS) // 2):
            j = len(filterS) - 1 - i
            if filterS[i] != filterS[j]:
                return False
        return True
        