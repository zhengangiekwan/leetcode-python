from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dict = defaultdict(list)
        for s in strs:
            cnt = [0] * 26
            for c in s:
                cnt[ord(c) - ord("a")] += 1
            dict[tuple(cnt)].append(s)
        return list(dict.values())


if __name__ == "__main__":
    sol = Solution()

    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    res = sol.groupAnagrams(strs)
    print(res)
