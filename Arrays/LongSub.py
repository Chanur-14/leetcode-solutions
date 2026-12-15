#Leetcode no : Longest Substring without Repeating Character
#Approach : Sliding Window + Two Pointers



class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        maxi = 0
        my_dict = {}
        n = len(s)
        while right < n:
            if s[right] in my_dict:
                left = max(left,my_dict[s[right]]+1)
            maxi = max(maxi,right-left+1)
            my_dict[s[right]] = right
            right += 1
        return maxi


#Alternative approach
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        max_length = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            max_length = max(max_length,right-left+1)
        return max_length
