#Topic : Arrays
#Approach : Variable sliding window
#leetcode no : 992
#difficulty : Medium
class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        def at_most(nums,k):
            left = 0
            freq = {}
            total = 0
            for right in range(len(nums)):
                freq[nums[right]] = freq.get(nums[right],0)+1
                while len(freq) > k:
                    freq[nums[left]] -= 1
                    if freq[nums[left]] == 0:
                        del freq[nums[left]]
                    left += 1
                total += right - left + 1
            return total
        return at_most(nums,k) - at_most(nums,k-1)
