class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        number_index = {}
        for i,num in enumerate(nums):
            number_index[num] = i
        
        for i,num in enumerate(nums):
            num2 = target-num
            if num2 in number_index and number_index[num2] != i:
                return [i,number_index[num2]] 
        
        return []
            
