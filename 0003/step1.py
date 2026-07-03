class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_to_index = {}
        max_length = 0
        left = 0
        for right, ch in enumerate(s):
            if ch in char_to_index and char_to_index[ch] >= left:
                left = char_to_index[ch] + 1
            max_length = max(max_length, right - left + 1)
            char_to_index[ch] = right
        return max_length
