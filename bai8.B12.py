"""Cho một chuỗi ký tự (một câu), hãy tách câu thành các từ, sau đó in ra tập hợp (set) chứa các từ khác nhau.

Input Format
Một dòng là một câu (các từ cách nhau bởi khoảng trắng).
Constraints
Độ dài câu không vượt quá 1000 ký tự.
Output Format
Một tập hợp (set) chứa các từ duy nhất xuất hiện trong câu (không phân biệt thứ tự)."""

s = input().strip().split()
print(set(s))