class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        stack = []
        curr = 1
        for num in target:
            while curr < num:
                stack.append("Push")
                stack.append("Pop")
                curr+=1
            stack.append("Push")
            curr+=1
        return stack

        
        