class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        res = 1
        temp_res = 1

        print(nums)

        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]+1:
                temp_res += 1
            if nums[i] == nums[i-1]:
                continue
            if nums[i] != nums[i-1]+1:
                temp_res = 1
            res = max(temp_res,res)


        return res