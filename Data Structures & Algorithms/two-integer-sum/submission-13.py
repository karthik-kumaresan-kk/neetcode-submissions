class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h_map={}
        for i,num in enumerate(nums):
            diff = target-num
            if diff in h_map: 
                return[min(i,h_map.get(diff)),max(i,h_map.get(diff))]
            h_map[num]=i