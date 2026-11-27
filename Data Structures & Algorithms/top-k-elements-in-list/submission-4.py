class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums)+1) ]
        for num in nums:
            count[num] = count.get(num,0) + 1
        
        for num,occr in count.items():
            freq[occr].append(num)
        
        res = []
        i = len(freq)-1
        while len(res)<k:
            if freq[i]!= None:
                res.extend(freq[i])
                i-=1
        
        return res