class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp=''
        for i in words:
            temp+=i
            if s==temp:
                return True
        return False