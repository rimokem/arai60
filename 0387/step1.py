class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen_characters = set()
        unique_to_index = {}
        for i, ch in enumerate(s):
            if ch not in seen_characters:
                unique_to_index[ch] = i
                seen_characters.add(ch)
                continue

            if ch in unique_to_index:
                del unique_to_index[ch]

        if not unique_to_index:
            return -1

        return min(index for index in unique_to_index.values())
