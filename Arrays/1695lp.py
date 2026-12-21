#Leetcode no : 1695 Maximum Erasure Value
#Topic: Array
#Difficulty : Medium
#Approach : Variable size window(sliding window)
#Time: \(O(n)\) — each element enters and leaves the window at most once.
#Space: \(O(n)\) — the set stores unique elements in the window.

class Solution:
    def maximumUniqueSubarray(self, nums: list[int]) -> int:
        left = 0
        current_sum = 0
        seen = set()
        max_score = 0
        for right in range(len(nums)):
            while nums[right] in seen:
                seen.remove(nums[left])
                current_sum -= nums[left]
                left += 1
            seen.add(nums[right])
            current_sum += nums[right]
            max_score = max(current_sum,max_score)
        return max_score
