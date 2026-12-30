class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        unique=[]
        for i in arr:
            if arr.count(i)==1:
                unique.append(i)
        if len(unique)<k:
            return ""
        else:
            return unique[k-1]