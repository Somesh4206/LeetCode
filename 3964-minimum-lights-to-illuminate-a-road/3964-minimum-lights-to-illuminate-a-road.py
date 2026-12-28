class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        r = -1

        for i, x in enumerate(lights):
            if x > 0:
                r = max(r, i + x)
            elif i <= r:
                lights[i] = -1

        l, gap, ans = n, 0, 0

        for i in range(n - 1, -1, -1):
            x = lights[i]

            if x > 0:
                l = min(l, i - x)

            if x == 0 and i < l:
                gap += 1
            else:
                ans += (gap + 2) // 3
                gap = 0

        return ans + (gap + 2) // 3