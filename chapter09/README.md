# Chapter 09: 분할 정복

## 제공 함수

- `merge_sort(values)`: 입력을 변경하지 않고 정렬된 새 리스트 반환
- `power(base, exponent)`: 음이 아닌 정수 지수의 거듭제곱 계산
- `fibonacci(n)`: 피보나치 수 F(n) 계산. F(0)=0, F(1)=1
- `thue_morse(k)`: 투에-모스 문자열의 k번째 값 반환. 첫 위치는 1

## 복잡도

- 병합 정렬: 원소 n개에 대해 시간 O(n log n), 보조 공간 O(n)
- 거듭제곱: 지수 e에 대해 O(log(e + 1))번의 곱셈
- 피보나치: O(log(n + 1))번의 2×2 행렬 곱셈
- 투에-모스: 0부터 센 인덱스의 이진 자릿수만큼 반복

거듭제곱과 피보나치의 복잡도는 연산 횟수 기준입니다.
Python에서는 정수가 커지면 개별 곱셈 비용도 증가합니다.

## 실행

Python 3이 필요하며 별도 패키지는 필요하지 않습니다.

```bash
python divide_and_conquer.py
python -m unittest -v
```