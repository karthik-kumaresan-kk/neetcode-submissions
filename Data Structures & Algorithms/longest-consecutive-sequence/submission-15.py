class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        res = 1
        nums.sort()
        temp = 1


        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]:
                continue
            if nums[i] == nums[i-1] + 1:
                temp += 1
            elif nums[i] != nums[i-1] + 1:
                temp = 1
            res = max(temp,res)
        
        return res