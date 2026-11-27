class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for number in nums:
            count[number] = count.get(number,0)+1 
        
        arr = []

        for number,occr in count.items():
            arr.append([occr,number])
        
        arr.sort()

        res = []
        while len(res)<k:
            res.append(arr.pop()[1])

        return res