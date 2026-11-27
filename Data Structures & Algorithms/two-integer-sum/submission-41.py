class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        number_index = {}
        for i,num in enumerate(nums):
            num2 = target-num
            if num2 in number_index:
                return [number_index[num2],i]
            number_index[num] = i
        
        return []