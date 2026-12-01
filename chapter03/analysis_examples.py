"""3장: 알고리즘 수행시간과 점화식 예제."""


# ============================================================
# 1. 수행시간 예제
# ============================================================

def factorial(n):
    """재귀 팩토리얼: 시간 복잡도 O(n)."""
    if n < 0:
        raise ValueError("n은 0 이상이어야 합니다.")

    if n <= 1:
        return 1

    return n * factorial(n - 1)


def pair_product_sum(values):
    """
    모든 원소 쌍의 곱을 더한다.

    반복 횟수: n × n
    시간 복잡도: Θ(n²)
    """
    total = 0

    for first in values:
        for second in values:
            total += first * second

    return total


def distinct_pair_product_sum(values):
    """
    서로 다른 위치의 원소 쌍을 한 번씩 계산한다.

    반복 횟수: n(n - 1) / 2
    시간 복잡도: Θ(n²)
    """
    total = 0

    for i in range(len(values) - 1):
        for j in range(i + 1, len(values)):
            total += values[i] * values[j]

    return total


def repeated_max_sum(values):
    """
    각 원소 쌍에 대해 리스트의 최댓값을 다시 찾는다.

    최댓값 탐색: O(n)
    바깥 반복: n × n
    전체 시간 복잡도: Θ(n³)

    성능 분석을 위한 예제이므로 의도적으로 중복 계산한다.
    """
    total = 0

    for _ in values:
        for _ in values:
            total += max(values)

    return total


# ============================================================
# 2. 점화식 예제
# ============================================================
# 아래 함수는 알고리즘을 실제 실행하는 대신,
# 점화식이 나타내는 작업량 T(n)을 계산한다.
#
# 주의: 함수 자체의 실행시간은 반환하는 작업량과 다를 수 있다.


def recurrence_linear(n, c=1):
    """
    T(n) = T(n - 1) + c
    T(1) = 1

    결과: T(n) = 1 + (n - 1)c
    c > 0일 때 Θ(n)
    """
    if n < 1 or c <= 0:
        raise ValueError("n은 1 이상, c는 양수여야 합니다.")

    return 1 + (n - 1) * c


def recurrence_quadratic(n, c=1):
    """
    T(n) = T(n - 1) + cn
    T(1) = 1

    결과: T(n) = 1 + c(2 + 3 + ... + n)
    c > 0일 때 Θ(n²)
    """
    if n < 1 or c <= 0:
        raise ValueError("n은 1 이상, c는 양수여야 합니다.")

    return 1 + c * (n * (n + 1) // 2 - 1)


def recurrence_n_log_n(n, c=1):
    """
    T(n) = 2T(n / 2) + cn
    T(1) = 1

    n이 2의 거듭제곱일 때:
    T(n) = n + cn log₂(n)
    c > 0일 때 Θ(n log n)
    """
    if n < 1 or n & (n - 1) != 0:
        raise ValueError("n은 1 이상의 2의 거듭제곱이어야 합니다.")

    if c <= 0:
        raise ValueError("c는 양수여야 합니다.")

    log_n = n.bit_length() - 1
    return n + c * n * log_n


if __name__ == "__main__":
    values = [1, 2, 3]

    print("factorial(5):", factorial(5))
    print("모든 원소 쌍의 곱:", pair_product_sum(values))
    print("서로 다른 위치의 원소 쌍의 곱:", distinct_pair_product_sum(values))
    print("최댓값 반복 합:", repeated_max_sum(values))

    print("선형 점화식 T(8):", recurrence_linear(8))
    print("제곱 점화식 T(8):", recurrence_quadratic(8))
    print("n log n 점화식 T(8):", recurrence_n_log_n(8))