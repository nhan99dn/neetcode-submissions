from collections import defaultdict
class Solution:

    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        #build map between prefixes ot word, given that prefix can form into word by adding lowercase letter into prefix at any place
        prefixes = defaultdict(set)
        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)):
                prefix = word[:i] + "#" + word[i+1:]
                prefixes[prefix].add(word)
        print(prefixes)

        #build undirected map
        edges = defaultdict(list)
        for _, words in prefixes.items():
            if len(words) == 1:
                continue
            wordList = list(words)
            for i, word in enumerate(wordList):
                edges[word].extend(wordList[:i] + wordList[i+1:])
        print(edges)

        # bfs
        visited, q, cur = set(), deque([(beginWord, 1)]), beginWord
        while q:
            (cur, step) = q.popleft()
            if cur in visited:
                continue
            print(cur, step)
            if cur == endWord:
                return step
            visited.add(cur)
            for nei in edges[cur]:
                q.append((nei, step + 1))
        return 0




                