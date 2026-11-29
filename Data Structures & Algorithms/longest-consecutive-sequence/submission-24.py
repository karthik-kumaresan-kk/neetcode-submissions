class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        res = 1
        nums_set = set(nums)

        for num in nums:
            if num-1 not in nums_set:
                for i in range(len(nums)):
                    if num+(i+1) in nums_set:
                        res = max(res,(i+2))
                    else:
                        break


        return res