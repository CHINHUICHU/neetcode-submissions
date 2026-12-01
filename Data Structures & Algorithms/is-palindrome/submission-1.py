class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        s = s.lower()
        s_new = ""
        for char in s:
            if char.isalnum():
                s_new += char
        
        i, j = 0, len(s_new) - 1

        while i <= j:
            print(i, j, s[i], s[j])
            if s_new[i] != s_new[j]:
                return False
            i += 1
            j -= 1
        
        return True
        