"""Cho một xâu kí tự,là tên của người dùng bạn hãy thực hiện tạo email từ tên người dùng.

Input Format
Xâu kí tự S chỉ bao gồm chữ cái in hoa và in thường.Xâu kí tự không quá 1000 kí tự.

Constraints
.

Output Format
In ra Email của người dùng.

Ví dụ:
Dữ liệu vào

NguyEn    VAn MaNh

Dữ liệu ra
manhnv@gmail.com
"""

s = input().strip().lower().split()
email = s[-1] + ''.join(word[0] for word in s[:-1])
print(email + '@gmail.com')