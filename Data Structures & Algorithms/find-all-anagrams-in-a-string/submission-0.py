class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p)>len(s):
            return []
        
        res = []
        sorted_p = "".join(sorted(p))
        print("sorted_p : ",sorted_p)

        for i in range(len(s)-len(p)+1):
            print("".join(sorted(s[i:i+len(p)])))
            if "".join(sorted(s[i:i+len(p)])) == sorted_p:
                res.append(i)
        
        return res