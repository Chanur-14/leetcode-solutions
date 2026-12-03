#Topic : Array
#Difficulty : Easy
#Approach : PRefix Sum
#Problem : Sum of all odd length subarray
class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        prefix = [0]*len(arr)
        prefix[0] = arr[0]
        for i in range(1,len(arr)):
            prefix[i] = prefix[i-1] + arr[i]
        
        total = 0
        for i in range(len(arr)):
            for j in range(i,len(arr)):
                length = (j-i+1)

                if length % 2 == 1:
                    if i == 0:
                        subarray_sum = prefix[j]
                    else:
                        subarray_sum = prefix[j] - prefix[i-1]
                    total += subarray_sum
        return total        
