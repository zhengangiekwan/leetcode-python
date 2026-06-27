from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            if sorted(s) == sorted(t):
                return True
        return False

    def isAnagram1(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            cnt_s = Counter(s)
            cnt_t = Counter(t)
            if cnt_s == cnt_t:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()

    s = "rat"
    t = "car"
    res = sol.isAnagram(s, t)
    print(res)
