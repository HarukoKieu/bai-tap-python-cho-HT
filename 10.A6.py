"""Thông tin về nhân viên bao gồm:

Mã nhân viên (tự động tăng theo thứ tự nhập, bắt đầu từ NV01)
Họ và tên
Lương cơ bản mỗi ngày công
Số ngày công
Chức vụ
Cách tính:

Tiền lương = lương cơ bản × số ngày công
Thưởng:

≥ 25 ngày công → thưởng 20% lương
22 ≤ số ngày công < 25 → thưởng 10% lương
< 22 ngày công → không thưởng
Phụ cấp chức vụ:

Giám Đốc: 250,000
Phó Giám Đốc: 200,000
Trưởng phòng: 180,000
Nhân viên: 150,000
Thu nhập = lương + thưởng + phụ cấp
Input:

Gồm 4 dòng lần lượt là:

Họ tên
Lương cơ bản
Số ngày công
Chức vụ
Constraints:

0 ≤ số ngày công ≤ 31
1 ≤ lương cơ bản ≤ 10^7
Output:

In ra 1 dòng gồm:

mã nhân viên
tên nhân viên
lương tháng
thưởng
phụ cấp
thu nhập
Các thông tin cách nhau một dấu cách."""


class Employee:
    id_counter = 1

    def __init__(self, name, base_salary, working_days, position):
        self.id = f"NV{Employee.id_counter:02d}"
        Employee.id_counter += 1

        self.name = name
        self.base_salary = base_salary
        self.working_days = working_days
        self.position = position

    def calculate_salary(self):
        return self.base_salary * self.working_days

    def calculate_bonus(self):
        salary = self.calculate_salary()

        if self.working_days >= 25:
            return salary * 0.2
        elif self.working_days >= 22:
            return salary * 0.1
        else:
            return 0
        
    def calculate_allowance(self):
        allowances = {
            "Giam Doc": 250000,
            "Pho Giam Doc": 200000,
            "Truong phong": 180000,
            "Nhan vien": 150000
        }

        return allowances.get(self.position, 0)
    
    def calculate_total_income(self):
        return (self.calculate_salary() + self.calculate_bonus() + self.calculate_allowance())

    def __str__(self):
        return (
            f"{self.id} {self.name} "
            f"{self.calculate_salary()} "
            f"{int(self.calculate_bonus())} "
            f"{self.calculate_allowance()} "
            f"{int(self.calculate_total_income())}"
        )

name = input()
base_salary = int(input())
working_days = int(input())
position = input()

employee = Employee(name, base_salary, working_days, position)

print(employee)
