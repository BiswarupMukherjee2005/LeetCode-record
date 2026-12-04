class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        flag=False
        for i in range(n):
            if s[i]==s[n-i-1]:
                min=i
                flag=True
                break
                
        return min if flag==True else -1;


        