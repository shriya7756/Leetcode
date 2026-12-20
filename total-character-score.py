class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        f=Counter(word)
        return sum(min(f[i],j) for i,j in zip(chars,limits))
