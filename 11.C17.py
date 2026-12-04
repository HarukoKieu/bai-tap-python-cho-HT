"""Sắp xếp danh sách liên kết (mô phỏng bằng list trong Python)

Danh sách liên kết (linked list) được mô phỏng bằng list trong Python. Nhập vào một danh sách số nguyên và sắp xếp danh sách đó theo thứ tự tăng dần.

Input
Dòng 1: Số nguyên N (1 ≤ N ≤ 100)
Dòng 2: N số nguyên
Output
In ra danh sách sau khi sắp xếp tăng dần, các phần tử cách nhau bởi dấu cách.
"""

n = int(input())
a = list(map(int, input().split()))

a.sort()
print(*a)