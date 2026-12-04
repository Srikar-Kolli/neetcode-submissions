class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0


        letter_count = {}


        for i in range(len(s1)):
            letter_count[s1[i]] = letter_count.get(s1[i], 0) + 1
            

        
        for r in range(len(s2)):
            if s2[r] in letter_count:
                letter_count[s2[r]] = letter_count.get(s2[r]) - 1

            while (s2[r] not in letter_count and r >= left)  or letter_count.get(s2[r], 0) < 0:
                if s2[left] in letter_count:
                    letter_count[s2[left]] = letter_count.get(s2[left], 0) + 1
                left += 1
         
            if sum(letter_count.values()) == 0:
                return True

            
        return False   






        




        

            

            
        