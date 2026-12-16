class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        
        pointer_map = {}

        left = 0
        lenght= 0

        for right in range(len(s)):
            if s[right] in pointer_map:
                left = max(pointer_map[s[right]]+1,left)
            pointer_map[s[right]] = right
            lenght = max(lenght,(right-left)+1)
        
        return lenght