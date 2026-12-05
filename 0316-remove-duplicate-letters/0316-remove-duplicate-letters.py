class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        stack = []
        ans = set()
        last = {}
        for i, ch in enumerate(s):
            last[ch] = i
        for i,ch in enumerate(s):
            if ch in ans:
                continue
            while stack and ch < stack[-1] and last[stack[-1]] > i:
                a = stack.pop()
                ans.remove(a)
            stack.append(ch)
            ans.add(ch)
        return ''.join(stack)
        