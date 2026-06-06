class Solution:
    def num_ways(self, n: int, k: int) -> int:
        if n == 1:
            return k
        if n == 2:
            return k * k

        transition = [[k - 1, k - 1], [1, 0]]
        powered = self.mat_pow(transition, n - 2)

        return powered[0][0] * (k * k) + powered[0][1] * k

    @staticmethod
    def mat_mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
        return [
            [
                a[0][0] * b[0][0] + a[0][1] * b[1][0],
                a[0][0] * b[0][1] + a[0][1] * b[1][1],
            ],
            [
                a[1][0] * b[0][0] + a[1][1] * b[1][0],
                a[1][0] * b[0][1] + a[1][1] * b[1][1],
            ],
        ]

    @staticmethod
    def mat_pow(mat: list[list[int]], n: int) -> list[list[int]]:
        result = [[1, 0], [0, 1]]
        base = mat
        while n > 0:
            if n % 2 == 1:
                result = Solution.mat_mul(result, base)
            base = Solution.mat_mul(base, base)
            n //= 2
        return result


solution = Solution()
print(solution.num_ways(3, 2))
print(solution.num_ways(2, 2))
