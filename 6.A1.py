"""Cho một danh sách gồm N số nguyên. Hãy tính tổng các phần tử trong danh sách.

Input Format:

Dòng đầu tiên chứa số nguyên N — số lượng phần tử trong danh sách.
Dòng thứ hai chứa N số nguyên, các số được phân tách bởi khoảng trắng.
Constraints:

1 ≤ N ≤ 1000
Mỗi phần tử trong danh sách thuộc đoạn [−1000, 1000]
Output Format:

Một số nguyên duy nhất là tổng của các phần tử trong danh sách."""

n = int(input())
numbers = list(map(int, input().split()))
print(sum(numbers))