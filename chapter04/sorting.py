"""4장: 정렬 알고리즘 구현."""

from random import Random


# ============================================================
# 1. 선택 정렬
# ============================================================

def selection_sort(values):
    """남은 구간에서 최솟값을 찾아 앞에 배치한다."""
    result = list(values)
    n = len(result)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if result[j] < result[min_index]:
                min_index = j

        result[i], result[min_index] = result[min_index], result[i]

    return result


# ============================================================
# 2. 버블 정렬
# ============================================================

def bubble_sort(values):
    """인접한 원소를 비교하고 필요하면 교환한다."""
    result = list(values)
    n = len(result)

    for end in range(n - 1, 0, -1):
        swapped = False

        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True

        # 교환이 없으면 이미 정렬된 상태다.
        if not swapped:
            break

    return result


# ============================================================
# 3. 삽입 정렬
# ============================================================

def insertion_sort(values):
    """각 원소를 앞쪽의 정렬된 구간에 삽입한다."""
    result = list(values)

    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


# ============================================================
# 4. 병합 정렬
# ============================================================

def merge_sort(values):
    """리스트를 나누어 정렬한 뒤 병합한다."""
    result = list(values)

    if len(result) <= 1:
        return result

    middle = len(result) // 2
    left = merge_sort(result[:middle])
    right = merge_sort(result[middle:])

    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


# ============================================================
# 5. 퀵 정렬
# ============================================================

def quick_sort(values):
    """피벗을 기준으로 작음, 같음, 큼 세 부분으로 나눈다."""
    result = list(values)

    if len(result) <= 1:
        return result

    pivot = result[len(result) // 2]

    smaller = [value for value in result if value < pivot]
    equal = [value for value in result if value == pivot]
    larger = [value for value in result if value > pivot]

    return quick_sort(smaller) + equal + quick_sort(larger)


# ============================================================
# 6. 힙 정렬
# ============================================================

def heap_sort(values):
    """최대 힙을 구성하고 최댓값부터 뒤쪽에 배치한다."""
    result = list(values)
    n = len(result)

    def sift_down(root, heap_size):
        """root에서 시작해 최대 힙 조건을 복구한다."""
        while True:
            left = 2 * root + 1
            right = 2 * root + 2
            largest = root

            if left < heap_size and result[left] > result[largest]:
                largest = left

            if right < heap_size and result[right] > result[largest]:
                largest = right

            if largest == root:
                return

            result[root], result[largest] = result[largest], result[root]
            root = largest

    # 마지막 부모 노드부터 최대 힙을 구성한다.
    for i in range(n // 2 - 1, -1, -1):
        sift_down(i, n)

    # 최댓값을 끝으로 보내고 힙의 크기를 줄인다.
    for end in range(n - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        sift_down(0, end)

    return result


if __name__ == "__main__":
    data = [4, 2, 8, 7, 3, 3, 5, 1, 9]

    algorithms = [
        selection_sort,
        bubble_sort,
        insertion_sort,
        merge_sort,
        quick_sort,
        heap_sort,
    ]

    print("원본:", data)

    for sort in algorithms:
        print(f"{sort.__name__:15}: {sort(data)}")