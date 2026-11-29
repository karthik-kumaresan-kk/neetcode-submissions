class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        res = 1
        nums_set = set(nums)

        for num in nums:
            if num-1 not in nums_set:
                streak = 1
                while num+streak in nums_set:
                    streak +=1
                    res = max(res,streak)

        return res