class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        left = 0
        chars_in_window = set()

        for right in range(len(s)):
            while s[right] in chars_in_window:
                chars_in_window.remove(s[left])
                left += 1

            max_length = max(max_length, right - left + 1)
            chars_in_window.add(s[right])

        return max_length
