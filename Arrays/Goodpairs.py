#Topic: Arrays
#Leetcode Problem: 1512. Number of Good Pairs
#Difficulty: Easy
#Time Complexity: O(n)
#Space Complexity: O(n)

from typing import List
class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = {}
        ans = 0
        for x in nums:
            if x in count:
                ans += count[x]
                count[x] += 1
            else:
                count[x] = 1
        return ans
#Alternative Approach 
#Approach : Hashing + Mathematics
class Solution:
    def numIdenticalPairs(self,nums:List[int])-> int:
        freq = {}
        for  i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        ans = 0
        for k in freq.values():
            ans += k*(k-1)//2
        return ans
