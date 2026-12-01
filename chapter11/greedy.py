"""11장: 거스름돈, 배낭 문제, 허프만 코딩."""

from collections import Counter
from fractions import Fraction
from heapq import heapify, heappop, heappush
from itertools import count


def greedy_change(coins, amount):
    """큰 동전부터 선택한다. 결과는 {동전 단위: 개수}, 실패하면 None."""
    coins = set(coins)
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("금액은 0 이상, 동전 단위는 양수여야 합니다.")

    used = {}
    for coin in sorted(coins, reverse=True):
        quantity, amount = divmod(amount, coin)
        if quantity:
            used[coin] = quantity

    return used if amount == 0 else None


def fractional_knapsack(items, capacity):
    """(무게, 가치) 목록에서 최대 가치와 각 물건을 담은 비율을 반환한다."""
    items = list(items)
    if capacity < 0 or any(w <= 0 or v < 0 for w, v in items):
        raise ValueError("용량과 가치는 0 이상, 무게는 양수여야 합니다.")

    order = sorted(
        range(len(items)),
        key=lambda i: Fraction(items[i][1], items[i][0]),
        reverse=True,
    )
    portions = [Fraction(0)] * len(items)
    total = Fraction(0)

    for i in order:
        if capacity == 0:
            break
        weight, value = items[i]
        taken = min(weight, capacity)
        portions[i] = Fraction(taken, weight)
        total += value * portions[i]
        capacity -= taken

    return total, portions


def knapsack_01(items, capacity):
    """DP로 최대 가치와 선택한 물건의 0부터 시작하는 인덱스를 반환한다."""
    items = list(items)
    if capacity < 0 or any(w <= 0 or v < 0 for w, v in items):
        raise ValueError("용량과 가치는 0 이상, 무게는 양수여야 합니다.")

    dp = [[0] * (capacity + 1) for _ in range(len(items) + 1)]

    for i, (weight, value) in enumerate(items, start=1):
        for limit in range(capacity + 1):
            dp[i][limit] = dp[i - 1][limit]
            if weight <= limit:
                dp[i][limit] = max(
                    dp[i][limit],
                    dp[i - 1][limit - weight] + value,
                )

    selected = []
    limit = capacity
    for i in range(len(items), 0, -1):
        # 값이 같으면 현재 물건을 선택하지 않아도 최적값을 얻을 수 있다.
        if dp[i][limit] != dp[i - 1][limit]:
            selected.append(i - 1)
            limit -= items[i - 1][0]

    return dp[-1][capacity], selected[::-1]


def huffman_codes(text):
    """문자별 허프만 코드를 반환한다. 한 종류의 문자에는 '0'을 부여한다."""
    serial = count()
    heap = [
        (frequency, next(serial), char)
        for char, frequency in Counter(text).items()
    ]
    if not heap:
        return {}

    heapify(heap)
    while len(heap) > 1:
        left_freq, _, left = heappop(heap)
        right_freq, _, right = heappop(heap)
        # 일련번호로 빈도가 같은 노드를 비교할 때의 순서를 정한다.
        heappush(heap, (left_freq + right_freq, next(serial), (left, right)))

    codes = {}
    stack = [(heap[0][2], "")]
    while stack:
        node, prefix = stack.pop()
        if isinstance(node, str):
            codes[node] = prefix or "0"
        else:
            left, right = node
            stack.append((right, prefix + "1"))
            stack.append((left, prefix + "0"))

    return codes


if __name__ == "__main__":
    print("800원의 탐욕 거스름돈:", greedy_change([500, 100, 50, 10], 800))
    print("400원 동전을 추가하면:", greedy_change([500, 400, 100, 50, 10], 800))

    items = [(2, 3), (3, 4), (4, 5), (5, 6)]
    print("분할 가능 배낭:", fractional_knapsack(items, 5))
    print("0/1 배낭:", knapsack_01(items, 5))

    text = "aaabaacdd"
    codes = huffman_codes(text)
    bits = "".join(codes[char] for char in text)
    print("허프만 코드:", codes)
    print("인코딩 결과:", bits, f"({len(bits)}비트)")