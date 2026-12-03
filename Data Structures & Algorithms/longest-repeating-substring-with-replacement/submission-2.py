class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        count_num = {}
        max_substring = 0


        for right in range(len(s)):

            count_num[s[right]] = count_num.get(s[right], 0) + 1
            current_window = right - left + 1

            replace_val = current_window - max(count_num.values())

            while replace_val > k:
                count_num[s[left]] = count_num.get(s[left], 0) -1
                left += 1
                current_window = right - left + 1
                replace_val = current_window - max(count_num.values())

                
            max_substring = max(current_window, max_substring)


        return max_substring



            





        