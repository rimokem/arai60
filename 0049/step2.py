from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_to_anagrams = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            sorted_to_anagrams[sorted_s].append(s)

        return list(sorted_to_anagrams.values())
