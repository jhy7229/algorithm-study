"""9장: 병합 정렬, 거듭제곱, 피보나치 수, 투에-모스 문자열."""


def merge_sort(values):
    """입력을 변경하지 않고 정렬된 새 리스트를 반환한다."""

    def sort(items):
        if len(items) <= 1:
            return items

        mid = len(items) // 2
        left = sort(items[:mid])
        right = sort(items[mid:])

        merged = []
        i = j = 0

        while i < len(left) and j < len(right):
            if right[j] < left[i]:
                merged.append(right[j])
                j += 1
            else:
                # 값이 같으면 원래 앞에 있던 왼쪽 원소를 먼저 선택한다.
                merged.append(left[i])
                i += 1

        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    return sort(list(values))


def power(base, exponent):
    """0 이상의 정수 지수에 대해 base ** exponent를 계산한다."""
    if exponent < 0:
        raise ValueError("exponent는 0 이상이어야 합니다.")
    if exponent == 0:
        return 1
    if exponent == 1:
        return base

    half = power(base, exponent // 2)
    squared = half * half
    return squared * base if exponent % 2 else squared


def _matrix_multiply(a, b):
    """2×2 행렬을 행 우선 순서의 4개 원소로 표현해 곱한다."""
    a00, a01, a10, a11 = a
    b00, b01, b10, b11 = b

    return (
        a00 * b00 + a01 * b10,
        a00 * b01 + a01 * b11,
        a10 * b00 + a11 * b10,
        a10 * b01 + a11 * b11,
    )


def fibonacci(n):
    """F(0)=0, F(1)=1인 피보나치 수열의 F(n)을 반환한다."""
    if n < 0:
        raise ValueError("n은 0 이상이어야 합니다.")

    def matrix_power(k):
        if k == 0:
            return (1, 0, 0, 1)

        half = matrix_power(k // 2)
        squared = _matrix_multiply(half, half)
        if k % 2:
            return _matrix_multiply(squared, (1, 1, 1, 0))
        return squared

    # 행렬 [[1, 1], [1, 0]]의 n제곱에서 오른쪽 위 원소가 F(n)이다.
    return matrix_power(n)[1]


def thue_morse(k):
    """투에-모스 문자열의 k번째 값(0 또는 1)을 반환한다. 첫 위치는 1."""
    if k < 1:
        raise ValueError("k는 1 이상이어야 합니다.")

    index = k - 1
    value = 0

    while index:
        value ^= index & 1
        index >>= 1

    return value


if __name__ == "__main__":
    print("병합 정렬:", merge_sort([4, 2, 8, 2, 1]))
    print("5의 12제곱:", power(5, 12))
    print("F(10):", fibonacci(10))
    print("투에-모스 처음 16자리:",
          "".join(str(thue_morse(k)) for k in range(1, 17)))