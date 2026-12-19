class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        var = ""
        for word in words:
            var+=word
            if var == s:
                return True
            if len(word) > len(s):
                return False
        return False
        