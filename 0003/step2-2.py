class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        left = 0

        for right in range(len(s)):
            found = s.find(s[right], left, right + 1)
            if found != right:
                left = found + 1
            max_length = max(max_length, right - left + 1)

        return max_length
