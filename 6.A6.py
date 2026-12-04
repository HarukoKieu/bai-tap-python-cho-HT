"""Cho một danh sách gồm N số nguyên (có thể có phần tử trùng lặp). Hãy loại bỏ các phần tử trùng lặp trong danh sách, nhưng giữ nguyên thứ tự xuất hiện đầu tiên.

Input Format:

Dòng đầu tiên chứa số nguyên N — số lượng phần tử trong danh sách.
Dòng thứ hai chứa N số nguyên, phân tách bởi khoảng trắng.
Constraints:

1 ≤ N ≤ 1000
Các phần tử thuộc đoạn [−10⁹, 10⁹]
Output Format:

Một dòng chứa danh sách sau khi loại bỏ trùng lặp, giữ nguyên thứ tự ban đầu, các phần tử cách nhau bởi dấu cách."""

n = int(input())
numbers = list(map(int, input().split()))

unique_numbers = []
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print(*unique_numbers)