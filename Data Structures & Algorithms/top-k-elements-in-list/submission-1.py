class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for number in nums:
            count[number] = count.get(number,0)+1 
        
        arr = []

        for number,occr in count.items():
            arr.append([occr,number])
        
        arr.sort()

        while len(arr)>k:
            arr.pop(0)
        
        res = []
        for countstring in arr:
            res.append(countstring[1])
        
        
        return res