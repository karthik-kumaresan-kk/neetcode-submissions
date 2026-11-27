class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num,0)+1

        heap = []

        for num,value in count.items():
            heapq.heappush(heap,(value,num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        i = 0
        while i<k:
            print(i,k)
            res.append(heapq.heappop(heap)[1])
            i+=1
        
        return res

        