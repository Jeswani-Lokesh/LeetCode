class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        
        @lru_cache(maxsize=None)
        def best(r, c):
            if r == n - 1:
                return triangle[r][c]
            return triangle[r][c] + min(best(r + 1, c), best(r + 1, c + 1))
        
        return best(0, 0)
        