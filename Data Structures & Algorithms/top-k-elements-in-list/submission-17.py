class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numcount  = {}
        for num in nums:
            numcount[num] = numcount.get(num,0)+1

        heap = []

        for num,count in numcount.items():
            heapq.heappush(heap,(count,num))
            if len(heap)>k:
                heapq.heappop(heap)
        
        res = []
        while k>len(res):
            res.append(heapq.heappop(heap)[1])
        
        return res