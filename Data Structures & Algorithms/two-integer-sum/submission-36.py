class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nummap = {}
        for i,num in enumerate(nums):
            nummap[num]=i
        print(nummap)

        res = []
        for i,num in enumerate(nums):
            diff = target - num
            diff_index = nummap.get(diff)
            #print(i,diff,diff_index)
            if diff_index!=i and diff in nummap:
                res.append(min(i,diff_index))
                res.append(max(i,diff_index))
                return res