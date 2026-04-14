from typing import List
from collections import deque


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def is_neighbor(s1: str, s2: str):
            if len(s1) != len(s2):
                raise ValueError("String must be of equl length.")
            if s1 == s2:
                return False
            difference_count = 0
            for i in range(len(s1)):
                if s1[i] != s2[i]:
                    difference_count += 1
                    if difference_count > 1:
                        return False
            return True

        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        if beginWord in word_set:
            word_set.remove(beginWord)

        queue = deque([(beginWord, 1)])
        while queue:
            word, step = queue.popleft()
            if word == endWord:
                return step
            for next_word in list(word_set):
                if next_word not in word_set:
                    continue
                if is_neighbor(word, next_word):
                    queue.append((next_word, step + 1))
                    word_set.remove(next_word)
        return 0
