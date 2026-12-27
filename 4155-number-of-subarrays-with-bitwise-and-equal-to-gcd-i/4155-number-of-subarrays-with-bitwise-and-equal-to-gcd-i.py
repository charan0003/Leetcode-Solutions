class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        ans = 0
        prev = defaultdict(int)

        for x in nums:
            curr = defaultdict(int)
            curr[(x,x)] +=1

            for (a,g) ,cnt in prev.items():
                curr[(a & x, gcd(g,x))] += cnt
            for (a,g) ,cnt in curr.items():
                if a == g:
                    ans += cnt
            prev = curr
        return ans 