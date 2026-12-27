class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x<70:
            fast_lvl = 70 - x
            can_gain = min(fast_lvl,t//fastRate)
            x += can_gain
            t -= can_gain * fastRate
        
        if x>=70 and x<100:
            slow_lvl = 100 - x
            can_gain = min(slow_lvl,t//slowRate)
            x += can_gain
        return x