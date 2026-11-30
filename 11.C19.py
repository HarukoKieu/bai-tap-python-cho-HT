"""Triển khai thuật toán QuickSort

Cho một danh sách số nguyên gồm N phần tử. Hãy tự cài đặt thuật toán QuickSort để sắp xếp danh sách theo thứ tự tăng dần.

⚠️ Không sử dụng hàm sort có sẵn của ngôn ngữ.

Input
Dòng 1: Số nguyên N (1 ≤ N ≤ 100)
Dòng 2: N số nguyên
Output
In ra danh sách đã được sắp xếp tăng dần, các phần tử cách nhau bởi dấu cách.
"""

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x < pivot]
    right = [x for x in arr[1:] if x >= pivot]
    return quicksort(left) + [pivot] + quicksort(right)

n = int(input())
a = list(map(int, input().split()))

print(*quicksort(a))