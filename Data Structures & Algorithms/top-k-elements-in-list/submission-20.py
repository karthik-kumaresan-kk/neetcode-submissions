class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numcount  = {}

        freq = [[] for _ in range(len(nums)+1)]

        for num in nums:
            numcount[num] = numcount.get(num,0)+1
        
        for num,count in numcount.items():
            freq[count].append(num)

        res = []
        for bucket in range(len(freq)-1,0,-1):
            for num in freq[bucket]:
                res.append(num)
                if k==len(res):
                    return(res)

        return res