from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        text_length = len(s)

        reachable = [False] * (text_length + 1)
        reachable[0] = True

        for i in range(1, text_length + 1):
            for j in range(i):
                if reachable[j] and s[j:i] in word_set:
                    reachable[i] = True
                    break

        return reachable[text_length]
