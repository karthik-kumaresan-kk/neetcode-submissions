class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:        
        for i in range(len(numbers)):
            l,r = i+1,len(numbers)-1
            number_2 = target - numbers[i]
            while r>=l:
                mid = l + (r-l)//2
                if number_2 == numbers[mid]:
                    return [i+1,mid+1]
                if number_2 > numbers[mid]:
                    l = mid + 1
                if number_2 < numbers[mid]:
                    r = mid - 1
        
        return []