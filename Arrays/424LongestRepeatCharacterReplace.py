#Leetcode no 424 : Longest Repeating character replacement 
#Topic : Array
#Difficulty : Medium
#Approach : Variable sized sliding window
#- Time: O(n)
# Space: O(1),
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        char_count = {}
        max_freq = 0
        max_length = 0
        for right in range(len(s)):
            if s[right] in char_count:
                char_count[s[right]] += 1
            else:
                char_count[s[right]] = 1
            max_freq = max(max_freq,char_count[s[right]])
            window_length = right - left + 1
            replacements = window_length - max_freq
            while replacements > k:
                char_count[s[left]] -= 1
                left += 1
                window_length = right - left + 1
                replacements = window_length - max_freq
            max_length = max(max_length,window_length)
        return max_length
