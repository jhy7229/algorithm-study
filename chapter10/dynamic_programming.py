"""10장: 동적 계획법과 2차원 누적합."""


def fibonacci(n):
    """F(0)=0, F(1)=1인 피보나치 수열의 F(n)을 반환한다."""
    if n < 0:
        raise ValueError("n은 0 이상이어야 합니다.")

    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def _matrix_shape(grid):
    if not grid or not grid[0]:
        raise ValueError("비어 있지 않은 행렬이어야 합니다.")

    cols = len(grid[0])
    if any(len(row) != cols for row in grid):
        raise ValueError("모든 행의 길이가 같아야 합니다.")
    return len(grid), cols


def min_path_sum(grid):
    """오른쪽과 아래로만 이동할 때 좌상단부터 우하단까지의 최소 합."""
    rows, cols = _matrix_shape(grid)
    dp = [0] * cols
    dp[0] = grid[0][0]

    for c in range(1, cols):
        dp[c] = dp[c - 1] + grid[0][c]

    for r in range(1, rows):
        dp[0] += grid[r][0]
        for c in range(1, cols):
            # 갱신 전 dp[c]는 위쪽, 갱신 후 dp[c-1]은 왼쪽의 최소 합이다.
            dp[c] = grid[r][c] + min(dp[c], dp[c - 1])

    return dp[-1]


def lcs_length(x, y):
    """연속하지 않아도 되는 최장 공통 부분수열의 길이를 반환한다."""
    if len(y) > len(x):
        x, y = y, x

    dp = [0] * (len(y) + 1)
    for a in x:
        diagonal = 0
        for j, b in enumerate(y, start=1):
            above = dp[j]
            if a == b:
                dp[j] = diagonal + 1
            else:
                dp[j] = max(above, dp[j - 1])
            diagonal = above

    return dp[-1]


def matrix_chain_cost(dims):
    """i번째 행렬이 dims[i] × dims[i+1]일 때 최소 스칼라 곱셈 횟수."""
    if len(dims) < 2 or any(d <= 0 for d in dims):
        raise ValueError("양의 행렬 차원을 두 개 이상 입력해야 합니다.")

    n = len(dims) - 1
    dp = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = min(
                dp[i][k] + dp[k + 1][j]
                + dims[i] * dims[k + 1] * dims[j + 1]
                for k in range(i, j)
            )

    return dp[0][n - 1]


class PrefixSum2D:
    """전처리 후 직사각형 구간합을 상수 시간에 반환한다."""

    def __init__(self, grid):
        self.rows, self.cols = _matrix_shape(grid)
        self._prefix = [[0] * (self.cols + 1) for _ in range(self.rows + 1)]
        p = self._prefix

        for r in range(self.rows):
            for c in range(self.cols):
                p[r + 1][c + 1] = (
                    grid[r][c] + p[r][c + 1] + p[r + 1][c] - p[r][c]
                )

    def query(self, r1, c1, r2, c2):
        """0부터 시작하는 좌표를 사용하며 양 끝 칸을 모두 포함한다."""
        if not (0 <= r1 <= r2 < self.rows and 0 <= c1 <= c2 < self.cols):
            raise ValueError("구간 좌표가 올바르지 않습니다.")

        p = self._prefix
        return p[r2 + 1][c2 + 1] - p[r1][c2 + 1] - p[r2 + 1][c1] + p[r1][c1]


def min_coins(coins, amount):
    """동전을 무제한 사용할 때 최소 개수. 만들 수 없으면 -1."""
    coins = sorted(set(coins))
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("금액은 0 이상, 동전 단위는 양수여야 합니다.")

    unreachable = amount + 1
    dp = [0] + [unreachable] * amount

    for total in range(1, amount + 1):
        for coin in coins:
            if coin > total:
                break
            dp[total] = min(dp[total], dp[total - coin] + 1)

    return -1 if dp[amount] == unreachable else dp[amount]


def knapsack_01(items, capacity):
    """각 (무게, 가치) 물건을 최대 한 번 골라 얻을 수 있는 최대 가치."""
    if capacity < 0:
        raise ValueError("용량은 0 이상이어야 합니다.")

    dp = [0] * (capacity + 1)
    for weight, value in items:
        if weight < 0:
            raise ValueError("무게는 0 이상이어야 합니다.")

        # 역순 갱신으로 같은 물건을 두 번 선택하지 않는다.
        for limit in range(capacity, weight - 1, -1):
            dp[limit] = max(dp[limit], dp[limit - weight] + value)

    return dp[capacity]


if __name__ == "__main__":
    print("F(10):", fibonacci(10))
    print("최소 경로 합:", min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))
    print("LCS 길이:", lcs_length("ABCBDAB", "BDCABA"))
    print("최소 곱셈 횟수:", matrix_chain_cost([10, 30, 5, 60]))
    print("2차원 구간합:", PrefixSum2D([[1, 2], [3, 4]]).query(0, 0, 1, 1))
    print("최소 동전 개수:", min_coins([1, 3, 4], 6))
    print("배낭 최대 가치:", knapsack_01([(2, 3), (3, 4), (4, 5)], 5))