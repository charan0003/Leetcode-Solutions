class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        seen = set()
        ans = 0
        for num in nums:
            if num in seen:
                ans += 1
            seen.add(num)
        return ans