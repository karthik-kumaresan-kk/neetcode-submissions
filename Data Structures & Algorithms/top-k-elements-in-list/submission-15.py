class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numcount = {}
        for num in nums:
            numcount[num] = numcount.get(num,0) + 1

        sorted_numcount = dict(sorted(numcount.items(), key=lambda item:item[1], reverse=True))

        res = []

        for number in sorted_numcount.keys():
             if len(res)<k:
                res.append(number)
        
        return res