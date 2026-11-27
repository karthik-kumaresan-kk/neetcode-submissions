class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] = count[num] + 1
            else :
                count[num] = 1

        sorted_count = []
        for number,count in count.items():
            sorted_count.append([count,number])
        
        sorted_count.sort()

        res = []
        i = 0;
        while i<k:
            num = sorted_count.pop()[1]
            res.append(num)
            i+=1
        
        return res