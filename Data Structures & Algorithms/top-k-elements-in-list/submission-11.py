class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count  = {}
        freq = [[] for _ in range(len(nums)+1)]

        for num in nums:
            count[num] = count.get(num,0) + 1

        for number,value in count.items():
            freq[value].append(number)
        
        res = []
        i = len(freq) - 1
        while len(res)<k:
            for num in freq[i]:
                res.append(num)
            i-=1
        
        return res