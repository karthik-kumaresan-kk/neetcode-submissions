class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nummap = {}
        for i,num in enumerate(nums):
            nummap[num]=i
        print(nummap)

        for i,num in enumerate(nums):
            diff = target - num
            diff_index = nummap.get(diff)
            #print(i,diff,diff_index)
            if diff in nummap and diff_index!=i:
                return[min(i,diff_index),max(i,diff_index)]