"""Trường Đại học XYZ tuyển sinh theo hình thức xét điểm thi ba môn Toán – Lý – Hóa.

Khu vực tuyển sinh được quy định bởi 3 ký tự đầu tiên trong mã thí sinh:

KV1: +0.5 điểm ưu tiên
KV2: +1.0 điểm ưu tiên
KV3: +2.5 điểm ưu tiên
Điểm trúng tuyển là 24 (sau khi đã cộng điểm ưu tiên).

Hãy in ra tình trạng trúng tuyển của thí sinh.

Input:

Gồm 5 dòng lần lượt là:

Mã thí sinh
Họ tên
Điểm Toán
Điểm Lý
Điểm Hóa
Constraints:

Mỗi điểm là số thực trong khoảng [0, 10].
Output:

Gồm các thông tin:

Mã thí sinh
Họ tên
Khu vực
Tổng điểm (sau khi cộng ưu tiên, có thể có 1 số thập phân; nếu phần thập phân = 0 thì in số nguyên)
Trạng thái: TRUNG TUYEN hoặc TRUOT"""

class Candidate:
    def __init__(self, code, name, math_score, physics_score, chemistry_score):
        self.code = code
        self.name = name
        self.math_score = math_score
        self.physics_score = physics_score
        self.chemistry_score = chemistry_score

    def get_area(self):
        area_code = self.code[:3]
        if area_code == "KV1":
            return "KV1"
        elif area_code == "KV2":
            return "KV2"
        elif area_code == "KV3":
            return "KV3"
        else:
            return "Unknown"

    def get_priority_points(self):
        area = self.get_area()
        if area == "KV1":
            return 0.5
        elif area == "KV2":
            return 1.0
        elif area == "KV3":
            return 2.5
        else:
            return 0.0

    def calculate_total_score(self):
        total_score = (
            self.math_score + self.physics_score + self.chemistry_score + self.get_priority_points()
        )
        return total_score

    def is_passed(self):
        return self.calculate_total_score() >= 24

    def __str__(self):
        total_score = self.calculate_total_score()
        status = "TRUNG TUYEN" if self.is_passed() else "TRUOT"
        total_score_str = str(int(total_score)) if total_score.is_integer() else f"{total_score:.1f}"
        return f"{self.code} {self.name} {self.get_area()} {total_score_str} {status}"

code = input()
name = input()
math_score = float(input())
physics_score = float(input())
chemistry_score = float(input())

candidate = Candidate(code, name, math_score, physics_score, chemistry_score)

print(candidate)