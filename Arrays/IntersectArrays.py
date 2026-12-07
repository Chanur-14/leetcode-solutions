#Topic : Arrays
#Problem Name : Intersection of Two arrays
#Approach : Hashing
#Difficulty :  Easy

class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        freq1 = {}
        for i in nums1:
            if i in freq1:
                freq1[i] += 1
            else:
                freq1[i] = 1  """freq1 = {1:2,2:2}"""
        freq2 = {}
        for i in nums2:
            if i in freq2:
                freq2[i] += 1
            else:
                freq2[i] = 1   """freq2 = {2:2}"""
        res = []
        for i in freq1:
            if i in freq2:
                res.append(i)
        return res
