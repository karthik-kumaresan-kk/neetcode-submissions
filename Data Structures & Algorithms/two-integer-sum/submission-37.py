class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count_map = {}
        for i,num in enumerate(nums):
            count_map[num] = i
        print(count_map)

        for i,num_1 in enumerate(nums):
            num_2 = target - num_1
            if num_2 in count_map and i!=count_map.get(num_2):
                return [i,count_map.get(num_2)]
