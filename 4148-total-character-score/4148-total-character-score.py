class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        freq = Counter(word)
        ans = 0
        for i in range(len(chars)):
            ans += min(freq[chars[i]],limits[i])
        return ans