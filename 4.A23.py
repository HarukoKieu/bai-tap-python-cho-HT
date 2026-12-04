"""Nhập vào một số nguyên không âm N và kiểm tra xem số đó có chia hết cho 2 hay không.

Input Format
Số nguyên không âm N, không quá 1000 chữ số.

Constraints
.

Output Format
In ra YES nếu N là số chia hết cho 2, ngược lại in ra NO."""

n = int(input())
print("YES" if n % 2 == 0 else "NO")