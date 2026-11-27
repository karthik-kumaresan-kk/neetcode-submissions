class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h_map = {}
        for i,num in enumerate(nums):
            h_map[num]=i
        
        print(h_map)
        for i,num in enumerate(nums):
            diff = target - num
            print(i,target,diff,h_map.get(diff))
            if diff in h_map and h_map.get(diff)!=i :
                return [min(i,h_map.get(diff)),max(i,h_map.get(diff))]

        
