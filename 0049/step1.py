from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_groups = defaultdict(list)
        for s in strs:
            sorted_s = tuple(sorted(s))
            anagrams_groups[sorted_s].append(s)

        return list(anagrams_groups.values())
