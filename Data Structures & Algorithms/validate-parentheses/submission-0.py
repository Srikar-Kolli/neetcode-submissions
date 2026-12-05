class Solution:
    def isValid(self, s: str) -> bool:
        ch_check = []
        ch_pair = {')': '(', '}': '{', ']': '['}

        for c in s:
            if c == '(' or c == '{' or c == '[':
                ch_check.append(c)

            else:
                if len(ch_check) == 0:
                    return False

                if ch_pair.get(c) != ch_check[-1]:
                    return False
                
                ch_check.pop()

        if len(ch_check) == 0:
            return True

        return False
                
        