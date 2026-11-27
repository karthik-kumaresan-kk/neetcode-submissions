class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        streak = 1
        temp_streak = 1
        nums.sort()

        print(nums)

        for i in range(1,len(nums)):
            if nums[i-1] == nums[i]:
                continue
            if nums[i-1]+1 == nums[i]:
                temp_streak += 1
            elif nums[i-1]+1 != nums[i]:
                temp_streak = 1
            streak = max(streak,temp_streak)
        

        return streak