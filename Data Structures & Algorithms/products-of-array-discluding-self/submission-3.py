class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:       
        
        res = []
        product = 1
        zero_count = 0

        for num in nums:
            if num != 0:
                product *= num
            else:
                zero_count += 1
        
        if zero_count>1:
            return [0]*len(nums)
            

        print("product: ",product)
        for i in range(len(nums)):
            if zero_count: res.append(0) if nums[i] else res.append(product)
            else:
                product_withoutself = product//nums[i]
                res.append(product_withoutself)
            #else:
            #    res.append(0)
        
        return res