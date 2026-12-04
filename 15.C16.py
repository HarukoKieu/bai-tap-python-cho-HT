"""Cho một ma trận 2D có R hàng và C cột, trong đó:

Mỗi hàng được sắp xếp tăng dần từ trái sang phải
Mỗi cột được sắp xếp tăng dần từ trên xuống dưới
Hãy tìm phần tử nhỏ thứ K (k-th smallest) trong ma trận.

Input
Dòng 1: Ba số nguyên R, C, K (1 ≤ R, C ≤ 50; 1 ≤ K ≤ R × C)
R dòng tiếp theo: mỗi dòng gồm C số nguyên – ma trận đã sắp xếp
Output
In ra giá trị của phần tử nhỏ thứ K trong ma trận."""

r, c, k = map(int, input().split())
matrix = []
for i in range(r):
    matrix.extend(map(int, input().split())) # extend để thêm các phần tử của dòng vào danh sách matrix

matrix.sort()

print(matrix[k - 1])