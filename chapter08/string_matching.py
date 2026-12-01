"""8장: KMP와 보이어-무어 문자열 매칭.

두 함수 모두 패턴이 나타나는 시작 인덱스를 리스트로 반환한다.
겹치는 일치도 포함한다. 인덱스는 0부터 시작한다.
"""


def prefix_table(pattern):
    """각 위치까지의 문자열에서 접두부와 접미부의 최대 일치 길이."""
    table = [0] * len(pattern)
    length = 0

    for i in range(1, len(pattern)):
        while length > 0 and pattern[i] != pattern[length]:
            length = table[length - 1]

        if pattern[i] == pattern[length]:
            length += 1
            table[i] = length

    return table


def kmp_search(text, pattern):
    """KMP 알고리즘으로 패턴이 나타나는 모든 위치를 찾는다."""
    if not pattern:
        return list(range(len(text) + 1))

    table = prefix_table(pattern)
    matches = []
    matched = 0

    for i, char in enumerate(text):
        while matched > 0 and char != pattern[matched]:
            matched = table[matched - 1]

        if char == pattern[matched]:
            matched += 1

        if matched == len(pattern):
            matches.append(i - len(pattern) + 1)
            # 겹치는 패턴도 찾기 위해 접두부 정보를 활용한다.
            matched = table[matched - 1]

    return matches


def good_suffix_table(pattern):
    """보이어-무어의 good suffix 이동 거리 테이블을 만든다."""
    m = len(pattern)
    shift = [0] * (m + 1)
    border = [0] * (m + 1)

    i = m
    j = m + 1
    border[i] = j

    # 일치한 접미부가 패턴 내부에 다시 나타나는 경우
    while i > 0:
        while j <= m and pattern[i - 1] != pattern[j - 1]:
            if shift[j] == 0:
                shift[j] = j - i
            j = border[j]

        i -= 1
        j -= 1
        border[i] = j

    # 접미부와 일치하는 접두부를 이용하는 경우
    j = border[0]
    for i in range(m + 1):
        if shift[i] == 0:
            shift[i] = j
        if i == j:
            j = border[j]

    return shift


def boyer_moore_search(text, pattern):
    """보이어-무어 알고리즘으로 패턴의 모든 위치를 찾는다."""
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []

    # 각 문자가 패턴에서 마지막으로 나타나는 위치
    last = {char: i for i, char in enumerate(pattern)}
    good_suffix = good_suffix_table(pattern)

    matches = []
    start = 0

    while start <= n - m:
        j = m - 1

        # 패턴의 오른쪽부터 비교한다.
        while j >= 0 and pattern[j] == text[start + j]:
            j -= 1

        if j < 0:
            matches.append(start)
            start += good_suffix[0]
        else:
            bad_character_shift = j - last.get(text[start + j], -1)
            start += max(
                1,
                bad_character_shift,
                good_suffix[j + 1],
            )

    return matches


if __name__ == "__main__":
    text = "BAABAABAB"
    pattern = "BAABAB"

    print("본문:", text)
    print("패턴:", pattern)
    print("KMP:", kmp_search(text, pattern))
    print("Boyer-Moore:", boyer_moore_search(text, pattern))

    # 겹치는 일치
    print("겹치는 일치:", kmp_search("ABABA", "ABA"))