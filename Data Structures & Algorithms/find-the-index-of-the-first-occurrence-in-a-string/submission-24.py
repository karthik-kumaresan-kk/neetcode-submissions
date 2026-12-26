class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle)>len(haystack):
            return -1
        
        def buildLPSlist(needle):
            lps = [0]*len(needle)
            prev = 0
            i = 1
            while i < len(needle):
                if needle[i] == needle[prev]:
                    prev += 1
                    lps[i] = prev
                    i += 1
                elif prev == 0:
                    i += 1
                else:
                    prev = lps[prev-1]
            
            return lps

        
        lps = buildLPSlist(needle)
        #print(lps)
        
        i = j = 0

        while i<len(haystack):
            if haystack[i] == needle[j]:
                i += 1
                j += 1
                #print("J: ",j)
                #print("Needle len: ", len(needle))
                if j == len(needle):
                    return i-j 
            elif j == 0:
                i += 1
            else:
                j = lps[j-1]
    
        return -1