class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = defaultdict(list)
        for num in nums:
            result[num] = result.get(num,0)+1
        
        count_arr=[]
        for num,cnt in result.items():
            count_arr.append([cnt,num])
        count_arr.sort()

        res = []
        while len(res) < k:
            res.append(count_arr.pop()[1])
        return res