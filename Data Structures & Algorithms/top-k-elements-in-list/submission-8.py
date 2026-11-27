class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num,0)+1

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