class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        seen = {}
        partition = []
        for i, ch in enumerate(s):
            if ch not in seen:
                partition.append((i, 1))
                seen[ch]=i
            else:
                totalcharacter = 1
                while partition:
                    idx, size=partition.pop()
                    if idx <= seen[ch]:
                        partition.append((idx, size + totalcharacter))
                        break
                    else:
                        totalcharacter += size # merge into new partition
        return [size for _, size in partition]