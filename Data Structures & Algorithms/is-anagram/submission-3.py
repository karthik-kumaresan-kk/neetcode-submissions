class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len (t): return False
        seen_list = [0]*26
        for i in range(len(s)):
            seen_list[ord(s[i])-ord('a')]+=1
            seen_list[ord(t[i])-ord('a')]-=1
        print(seen_list)
        eval = 0
        for num in seen_list:
            if num != 0: return False
        return True
