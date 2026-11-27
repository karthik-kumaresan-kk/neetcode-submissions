class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numcount = {}
        for num in nums:
            numcount[num] = numcount.get(num,0) + 1

        sorted_count = []

        for num,count in numcount.items():
            sorted_count.append([count,num])

        sorted_count.sort()

        res = []
        while len(res)<k:
            res.append(sorted_count.pop()[1])
        
        return res