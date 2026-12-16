#Leetcode no : 904
#Topic : Arrays
#Approach : Hashing + sliding window
#Difficulty : Medium
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        fruit_count = {}
        max_length = 0
        for right in range(len(fruits)):
            fruit_count[fruits[right]] = fruit_count.get(fruits[right],0)+1
            while len(fruit_count) > 2:
                fruit_count[fruits[left]] -= 1
                if fruit_count[fruits[left]] == 0:
                    del fruit_count[fruits[left]]
                left += 1
            window = right - left + 1
            max_length = max(max_length,window)
        return max_length
        
