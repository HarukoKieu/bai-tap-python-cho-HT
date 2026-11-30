"""Cho một xâu S có không quá 1000 kí tự, thực hiện sắp xếp các từ trong xâu theo thứ tự chiều dài tăng dần, trong trường hợp có nhiều từ có cùng chiều dài thì từ có thứ tự từ điển nhỏ hơn sẽ xếp trước.

Input Format
Dòng duy nhất chứa xâu S có không quá 1000 kí tự.

Constraints
.

Output Format
Liệt kê các từ trong xâu theo thứ tự đầu bài yêu cầu."""

s = input()
words = s.split()
words.sort(key=lambda x: (len(x), x))
print(' '.join(words))