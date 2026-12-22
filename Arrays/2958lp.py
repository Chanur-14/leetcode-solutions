#Leetcode no : Length Longest Subarray at most k frequency character
#Topic : Arrays
#Difficulty : Medium
#Approach : Variable size sliding window
#- Time: O(n)
#- Space: O(n) in the worst case.
class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        left = 0
        max_length = 0
        freq = {}
        for right in range(len(nums)):
            freq[nums[right]] = freq.get(nums[right],0)+1
            while freq[nums[right]] > k:
                freq[nums[left]] -= 1
                left += 1
                if freq[nums[left]] == 0:
                    del freq[nums[left]]
            max_length = max(max_length,right-left+1)
        return max_length
