import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        #clean the ip string 
        s = re.sub(r'[^a-zA-Z0-9]', '', s)
        return s.lower() == s.lower()[::-1]
        # return s.lower() == ''.join(reversed(s.lower()))