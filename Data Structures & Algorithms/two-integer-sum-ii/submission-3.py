class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:        
        seen = {}
        for i,num in enumerate(numbers):
            num_2 = target - num
            if num_2 in seen:
                return [seen[num_2]+1,i+1]
            seen[num] = i
        
        return [0,0]