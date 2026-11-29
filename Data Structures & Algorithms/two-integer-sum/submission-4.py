class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        s = {}
        for i , n in enumerate(nums):
            s[n] = i 

        
        for i, n in enumerate(nums):
            j = target-n

            if j in s and s[j] != i:
                return [i , s[j]]

        return []
