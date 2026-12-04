"""Cho một tuple có thể lồng nhau nhiều cấp. Hãy tạo một tuple mới bao gồm tất cả phần tử không phân cấp (làm phẳng tuple ban đầu), theo thứ tự duyệt trái → phải.

Input Format
Một dòng biểu diễn một tuple (có thể gồm các tuple con), ví dụ: (1, 2, (3, 4), 5)
Constraints
Tổng số phần tử trong toàn bộ cấu trúc (kể cả lồng) không vượt quá 100.
Các phần tử hữu hiệu cần lấy là số nguyên.
Output Format
In ra một tuple chỉ gồm các phần tử int đã được làm phẳng."""


def flatten_tuple(data):
    result = []

    for item in data:
        if isinstance(item, tuple):
            result.extend(flatten_tuple(item))
        else:
            result.append(item)

    return tuple(result)

t = eval(input())
print(flatten_tuple(t))
