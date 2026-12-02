#Topic : Array
#Difficulty : Easy
#Appraoch : PRefixSUm

class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        prefix = [0]*len(nums)
        prefix[0] = nums[0]
        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] + nums[i]
        total = sum(nums)
        left = []
        right = []
        for i in range(len(nums)):
            lsum = prefix[i] - nums[i]
            left.append(lsum)
        for i in range(len(nums)):
            rsum = total - prefix[i]
            right.append(rsum)
        for i in range(len(nums)):
            if left[i] == right[i]:
                return i
        return -1
