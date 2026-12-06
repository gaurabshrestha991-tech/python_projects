class Solution:
    def repeatedSubstringPattern(self,s: str) -> bool:
        doubled = s + s
        return s in doubled[1 : -1]
    
sol = Solution()

print(sol.repeatedSubstringPattern("abab"))
print(sol.repeatedSubstringPattern("aba"))
print(sol.repeatedSubstringPattern("abcabc"))
