class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n

        # step 1. left -> right
        # answer[i] = nums[0] * nums[1] * nums[2] * ... * nums[i-1]

        left = 1
        for i in range(n):
            answer[i] = left
            left *= nums[i]

        # step 2. right -> left
        # answer[i] *= nums[i+1] * nums[i+2] * ... * nums[n-1]
        right = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= right
            right *= nums[i]

        return answer


if __name__ == "__main__":
    sol = Solution()

    nums = [1, 2, 3, 4]
    res = sol.productExceptSelf(nums)
    print(res)  # [2*3*4, 1*3*4, 1*2*4, 1*2*3]
