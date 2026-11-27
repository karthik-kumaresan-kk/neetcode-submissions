class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h_map={}
        for i,num in enumerate(nums):
            diff = target-num
            if diff in h_map: 
                return[h_map.get(diff),i]
            h_map[num]=i