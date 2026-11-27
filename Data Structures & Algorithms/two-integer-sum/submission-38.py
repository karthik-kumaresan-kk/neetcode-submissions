class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count_map = {}
        for i,num1 in enumerate(nums):
            num2 = target - num1
            if num2 in count_map:
                return[count_map[num2],i]
            count_map[num1] = i
        return[]
