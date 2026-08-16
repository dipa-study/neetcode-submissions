import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True
        


        #clean the ip string - O(n) time & O(n) space
        # s = re.sub(r'[^a-zA-Z0-9]', '', s)
        # return s.lower() == s.lower()[::-1]
        # return s.lower() == ''.join(reversed(s.lower()))