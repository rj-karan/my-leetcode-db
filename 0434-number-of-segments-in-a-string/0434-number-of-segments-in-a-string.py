class Solution:
    def countSegments(self, s: str) -> int:
        s = " " + s
        n = len(s)
        cnt = 0
        for i in range(1, n):
            if s[i - 1] == " " and s[i] != " ":
                cnt += 1
        return cnt