"""Đề bài:

Trường phổ thông XYZ tính lương giáo viên theo quy tắc sau:

Mỗi giáo viên có mã ngạch gồm 4 ký tự:

2 ký tự đầu là chức vụ:

HT: Giáo viên kiêm nhiệm Hiệu trưởng
HP: Giáo viên kiêm nhiệm Hiệu phó
GV: Giáo viên thường
2 ký tự số cuối là hệ số bậc lương (không quá 20)
Lương cơ bản của mỗi giáo viên có thể khác nhau.

Phụ cấp quy định như sau:

HT: 2.000.000
HP: 900.000
GV: 500.000
Thu nhập = lương cơ bản × hệ số bậc lương + phụ cấp.

Hãy tính lương cho 1 giáo viên theo quy tắc trên.

Input:

Gồm 3 dòng:

Mã ngạch
Họ tên
Lương cơ bản
Constraints:

Lương cơ bản là số nguyên không quá 10^6.
Output:

In ra các thông tin:

mã ngạch
họ tên
bậc lương
thu nhập
Các thông tin viết cách nhau đúng 1 dấu cách.
"""


class Teacher:
    def __init__(self, code, name, base_salary):
        self.code = code
        self.name = name
        self.base_salary = base_salary

    def get_salary_level(self):
        return int(self.code[2:])

    def get_allowance(self):
        position = self.code[:2]

        if position == "HT":
            return 2000000
        elif position == "HP":
            return 900000
        else:
            return 500000

    def get_income(self):
        return self.base_salary * self.get_salary_level() + self.get_allowance()

    def print_information(self):
        print(self.code, self.name, self.get_salary_level(), self.get_income())


teacher = Teacher(input(), input(), int(input()))
teacher.print_information()
