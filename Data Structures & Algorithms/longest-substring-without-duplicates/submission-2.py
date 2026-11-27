class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        result = 0

        substring = set()
        

        for r in range(len(s)):
            while s[r] in substring:
                substring.remove(s[l])
                l += 1

            substring.add(s[r])
            result = max(result, r - l + 1)
            

        return result





        





