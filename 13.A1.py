"""Tạo NumPy array và in thông tin cơ bản

Cho một danh sách số nguyên. Hãy tạo một NumPy array từ danh sách đó, sau đó in ra các thông tin sau:

Mảng (array)
Kiểu dữ liệu (dtype)
Kích thước mảng (shape)
Input
Dòng 1: Số nguyên N – số lượng phần tử
Dòng 2: N số nguyên, cách nhau bởi dấu cách
Output
In ra lần lượt trên 3 dòng:

Array
Kiểu dữ liệu (dtype)
Kích thước (shape)
"""

import numpy as np

n = int(input())
a = np.array(list(map(int, input().split())))

print(a)
print(a.dtype)
print(a.shape)