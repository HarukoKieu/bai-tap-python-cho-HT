"""Trong một buổi học toán, giáo viên viết 2 số nguyên, A và B, và yêu cầu Tèo thực hiện phép cộng. Tèo không bao giờ tính toán sai, nhưng thỉnh thoảng cậu ta chép các con số một cách không chính xác. Lỗi duy nhất của Tèo là ghi nhầm '5' thành '6' hoặc ngược lại. Cho hai số, A và B, tính tổng nhỏ nhất và lớn nhất mà Tèo có thể nhận được.

Input Format
Có một dòng chứa hai số nguyên dương A và B ( 1 ≤ A, B ≤ 2*10^9).

Constraints
.

Output Format
In ra 2 số nguyên cách nhau một dấu cách, tổng nhỏ nhất và lớn nhất có thể nhận được.

Ví dụ:
Dữ liệu vào
11 25
Dữ liệu ra
36 37"""

a, b = input().split()

min_sum = int(a.replace('6', '5')) + int(b.replace('6', '5'))
max_sum = int(a.replace('5', '6')) + int(b.replace('5', '6'))

print(min_sum, max_sum)     