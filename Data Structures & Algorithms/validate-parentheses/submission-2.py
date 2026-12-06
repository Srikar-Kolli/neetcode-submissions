class Solution:
    def isValid(self, s: str) -> bool:
        ch_check = []
        ch_pair = {')': '(', '}': '{', ']': '['}

        for c in s:
            if c in ch_pair:
                if ch_check and ch_check[-1] == ch_pair.get(c):
                    ch_check.pop()

                else:
                    return False
            else:
                ch_check.append(c)

        if not ch_check:
            return True
            
        return False
                
        