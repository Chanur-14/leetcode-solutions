#leetcode no : 1493. Longest Subarray of 1's After Deleting One Element
#Topic : Array
#Difficulty : Medium
#Approach : Variable size silding window 
#Time: (O(n))
#Space: (O(1))

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zero_count = 0
        max_length = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            while zero_count > 1:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            window_length = right - left + 1
            window_length -= 1
            max_length = max(max_length,window_length)
        return max_length
