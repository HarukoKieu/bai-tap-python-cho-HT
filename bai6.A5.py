"""Cho một danh sách gồm N chuỗi. Hãy nối tất cả các chuỗi trong danh sách thành một chuỗi duy nhất (không thêm dấu cách).

Input Format:

Dòng đầu tiên chứa số nguyên N — số lượng chuỗi.
Dòng thứ hai chứa N chuỗi, phân tách bởi khoảng trắng.
Constraints:

1 ≤ N ≤ 1000
Mỗi chuỗi không chứa khoảng trắng.
Output Format:

Một dòng chứa chuỗi kết quả sau khi nối.
"""

n = int(input())
strings = input().split()
print(''.join(strings))