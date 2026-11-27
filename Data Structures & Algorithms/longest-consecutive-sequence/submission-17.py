class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        res = 1
        num_set = set(nums)

        for num in num_set:
            if num-1 not in num_set:
                current = 1
                while num+current in num_set:
                    current += 1
                    res = max(current,res)
        

        return res