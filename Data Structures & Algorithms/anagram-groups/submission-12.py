class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_words = defaultdict(list)
        for word in strs:
            count = [0]*26
            for letter in word:
                count[ord(letter)-ord("a")] += 1
            grouped_words[tuple(count)].append(word)
        return list(grouped_words.values())