"""toán quản lý danh sách mặt hàng. Mỗi mặt hàng có thông tin:

Mã mặt hàng: tự động tăng, bắt đầu từ MH0001.
Tên mặt hàng: xâu ký tự độ dài ≤ 100.
Đơn vị tính: xâu ký tự độ dài ≤ 10.
Giá mua: số nguyên dương ≤ 7 chữ số.
Giá bán: số nguyên dương ≤ 7 chữ số.
Lợi nhuận của mặt hàng = giá bán - giá mua.

Yêu cầu:

Sắp xếp danh sách mặt hàng theo lợi nhuận giảm dần.
Nếu lợi nhuận bằng nhau thì sắp xếp theo mã mặt hàng tăng dần.
Input:

Dòng đầu: số nguyên M – số mặt hàng (≤ 5000).
Tiếp theo là thông tin của M mặt hàng, mỗi mặt hàng gồm 4 dòng:

Tên mặt hàng
Đơn vị tính
Giá mua
Giá bán
Output:

In ra danh sách các mặt hàng sau khi sắp xếp, mỗi dòng gồm:

Mã mặt hàng
Tên mặt hàng
Đơn vị tính
Giá mua
Giá bán
Lợi nhuận
"""


class Item:
    def __init__(self, code, name, unit, purchase_price, selling_price):
        self.code = code
        self.name = name
        self.unit = unit
        self.purchase_price = purchase_price
        self.selling_price = selling_price
        self.profit = selling_price - purchase_price

    def __str__(self):
        return (
            f"{self.code} {self.name} {self.unit} "
            f"{self.purchase_price} {self.selling_price} {self.profit}"
        )


n = int(input())
items = []

for i in range(n):
    name = input().strip()
    unit = input().strip()
    purchase_price = int(input().strip())
    selling_price = int(input().strip())

    code = f"MH{str(i + 1).zfill(4)}"

    item = Item(code, name, unit, purchase_price, selling_price)
    items.append(item)

items.sort(key=lambda x: x.profit, reverse=True)

for item in items:
    print(item)
