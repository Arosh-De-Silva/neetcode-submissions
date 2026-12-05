class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_letters = {} # Letter --> Frequency
        t_letters = {} # Letter --> Frequency
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            s_letters[s[i]] = s_letters.get(s[i], 0) + 1
            t_letters[t[i]] = t_letters.get(t[i], 0) + 1
        return s_letters == t_letters

        




















        '''
        s_letters = {}
        t_letters = {}
        if len(s) != len(t):
            return False
        else:
            for i in range(len(s)):
                s_letters[s[i]] = s_letters.get(s[i], 0) + 1
                t_letters[t[i]] = t_letters.get(t[i], 0) + 1
        return s_letters == t_letters
        '''