from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        reachable = [0]
        visited = set()
        while reachable:
            start = reachable.pop()
            if start == len(s):
                return True
            if start in visited:
                continue
            visited.add(start)
            for word in wordDict:
                if s.startswith(word, start):
                    reachable.append(start + len(word))
        return False
