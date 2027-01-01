class Solution:
    def minimumFlips(self, n: int) -> int:
        s = bin(n)[2:] 
        count = 0
        for i in range(len(s) // 2):
            if(s[i] != s[len(s) - 1 - i]):
                count += 2
        return count
