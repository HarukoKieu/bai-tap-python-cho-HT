"""Cho một xâu kí tự S chỉ bao gồm các chữ cái in thường, hãy tìm xâu con liên tiếp chứa các kí tự giống nhau dài nhất, nếu có nhiều xâu con thỏa mãn thì chọn xâu con có thứ tự từ điển lớn nhất.

Input Format
Một dòng duy nhất chứa xâu S, không quá 1000 kí tự.

Constraints
.

Output Format
In ra đáp án đề bài."""


s = input().strip()

best_char = ''
best_count = 0

current_char = s[0]
current_count = 1

for i in range(1, len(s)):
    if s[i] == current_char:
        current_count += 1
    else:
        if (current_count > best_count or (current_count == best_count and current_char > best_char)):
            best_count = current_count
            best_char = current_char

        current_char = s[i]
        current_count = 1

if (current_count > best_count or (current_count == best_count and current_char > best_char)):
    best_count = current_count
    best_char = current_char

print(best_char * best_count)
