class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        count = [0]*26
        for i in range(len(s)):
            count[ord(s[i])-ord("a")] += 1
            count[ord(t[i])-ord("a")] -= 1
        
        print(count)

        j=0
        while(j<len(count)):
            if count[j] != 0:
                return False
            j+=1

        
        return True