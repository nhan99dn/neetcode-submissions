class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        hmap = {
            "2": list("abc"),
            "3": list("def"),
            "4": list("ghi"),
            "5": list("jkl"),
            "6": list("mno"),
            "7": list("pqrs"),
            "8": list("tuv"),
            "9": list("wxyz")
        }

        def dfs(numbers):
            if len(numbers) == 0:
                return []
            if len(numbers) == 1:
                return hmap[numbers[0]]
            
            res = []
            for combo in dfs(numbers[1:]):
                for ch in hmap[numbers[0]]:
                   res.append(ch + combo) 
            return res
        
        return dfs(digits)
