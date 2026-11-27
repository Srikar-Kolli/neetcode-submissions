class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        current_size = 0
        max_size = 0

        substring = set()
        

        while right < len(s):
            while s[right] in substring:
                substring.remove(s[left])
                left += 1

            substring.add(s[right])
            current_size = len(substring)
            right += 1
            
            if current_size > max_size:
                max_size = current_size


        return max_size






        





