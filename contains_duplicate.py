class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hash_set = set()

        for n in nums:
            if n in hash_set:
                return True
            hash_set.add(n)
        return False


if __name__ == "__main__":
    sol = Solution()

    nums = [1, 2, 3, 1]
    res = sol.containsDuplicate(nums)
    print(res)
