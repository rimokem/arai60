from collections import defaultdict, deque
from typing import List, Iterator


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def generate_patterns(word: str) -> Iterator[tuple[str, str]]:
            for i in range(len(word)):
                yield (word[:i], word[i + 1 :])

        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        if beginWord in word_set:
            word_set.remove(beginWord)

        pattern_to_words = defaultdict(list)
        for word in word_set:
            for pattern in generate_patterns(word):
                pattern_to_words[pattern].append(word)

        frontier = deque([(beginWord, 1)])
        while frontier:
            word, step = frontier.popleft()
            if word == endWord:
                return step

            for pattern in generate_patterns(word):
                for neighbor in pattern_to_words[pattern]:
                    if neighbor in word_set:
                        word_set.remove(neighbor)
                        frontier.append((neighbor, step + 1))

        return 0
