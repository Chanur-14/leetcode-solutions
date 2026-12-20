#Leetcode 238 : Product of array except self
#Topic : Array
#Difficulty  :Medium
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        prefix = [1]*n
        prefix[0] = nums[0]
        for i in range(1,n):
            prefix[i] = prefix[i-1]*nums[i]
        suffix = [1]*n
        suffix[-1] = nums[-1]
        for i in range(n-2,-1,-1):
            suffix[i] = suffix[i+1]*nums[i]
        answer = [1] * n
        for i in range(n):
            left = prefix[i-1] if i > 0 else 1
            right = suffix[i+1] if i < n-1 else 1
            answer[i] = left * right
        return answer
