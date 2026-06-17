# 1. Việc gán trực tiếp 'order_table1.total_amount = 0' từ bên ngoài đang vi phạm
#    tính chất cốt lõi: Tính đóng gói (Encapsulation) trong lập trình hướng đối tượng.
   
# 2. Để ngăn chặn việc truy cập và gán giá trị tự do từ bên ngoài, ta cần đổi tên 
#    thuộc tính 'total_amount' thành '__total_amount' (thêm 2 dấu gạch dưới vào trước)
#    để kích hoạt cơ chế Name Mangling trong Python.
   
# 3. Sau khi che giấu thuộc tính, để các phần khác có thể "xem" được tổng tiền ở chế độ 
#    chỉ đọc (read-only), ta cần dùng Decorator: @property

# 4. Tại dòng lệnh 'self.vat_rate = new_rate' trong hàm 'update_vat_rate', Python thực chất
#    không sửa biến Class chung mà lại tạo ra một biến Instance mới trùng tên 'vat_rate' 
#    nằm riêng bên trong đối tượng 'order_table1'. Điều này khiến các đối tượng khác 
#    (như order_table2) không hề nhận được mức thuế mới.

# 5. Để cập nhật hệ thống đồng bộ cho TOÀN BỘ các hóa đơn, ta phải cấu trúc lại hàm 
#    'update_vat_rate' bằng Decorator '@classmethod' và thay tham số 'self' bằng 'cls'.

class CoffeeOrder:
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  

    @property
    def total_amount(self):
        return self.__total_amount

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate


if __name__ == "__main__":
    order_table1 = CoffeeOrder("Bàn 1")
    order_table2 = CoffeeOrder("Bàn 2")

    order_table1.add_item(50000)
    order_table2.add_item(30000)

    try:
        order_table1.total_amount = 0
    except AttributeError:
        pass
        
    CoffeeOrder.update_vat_rate(0.08)

    print(f"Tổng tiền {order_table1.table_number} (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
    print(f"Thuế VAT đang áp dụng cho {order_table1.table_number}: {order_table1.vat_rate * 100}%")
    print(f"Thuế VAT đang áp dụng cho {order_table2.table_number}: {order_table2.vat_rate * 100}%")