"""Cho một số nguyên không âm N, hãy tính tổng các chữ số của N.

Input Format
Số nguyên không âm N, không quá 1000 chữ số.

Constraints
.

Output Format
In ra tổng chữ số."""

n = int(input())
sum_of_digits = sum(int(digit) for digit in str(n))
print(sum_of_digits)