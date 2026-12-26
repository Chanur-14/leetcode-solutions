#leetcode no : Toggle Light Bulbs
#difficulty : Easy
#Appraoch : Hashing
#Topic : Array

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lst = []
        freq = {}
        for i in bulbs:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        for key,value in freq.items():
            if value%2 != 0:
                lst.append(key)
            lst.sort()
        return lst
