"""
===================================================================
TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE
===================================================================
1. Class Attributes (Thuộc tính Lớp):
   - Tên biến: _vat_rate | Ý nghĩa: Lưu trữ tỷ lệ thuế VAT áp dụng chung cho toàn bộ nhà hàng (Mặc định: 0.08 tương đương 8%).

2. Instance Attributes (Thuộc tính Đối tượng):
   - Quyền Public: capacity | Ý nghĩa: Sức chứa tối đa của bàn (số người).
   - Quyền Private (Có dấu __): 
        + __table_id: Mã số định danh duy nhất của bàn (VD: TB01).
        + __current_bill: Số tiền tạm tính hiện tại của bàn.

3. Methods (Các Phương thức):
   - Hàm khởi tạo __init__(self, table_id, capacity): Khởi tạo mã bàn (tự động chuyển thành in hoa) và sức chứa. Trạng thái số tiền __current_bill mặc định bằng 0.
   - Getters (Các @property): 
        + table_id: Đọc mã bàn.
        + current_bill: Đọc số dư tạm tính.
        + status: Tính toán trạng thái động. Trả về "Có khách" nếu __current_bill > 0, ngược lại "Đang trống".
   - Instance Methods: 
        + order_dish(self, amount) | Tham số: amount | Logic: Cộng tiền vào __current_bill (Bẫy 5).
        + cancel_dish(self, amount) | Tham số: amount | Logic: Trừ tiền khỏi __current_bill nhưng không được vượt quá số dư (Bẫy 2).
        + checkout(self) | Logic: Tính tổng tiền gồm VAT, sau đó reset __current_bill về 0 (Bẫy 3).
   - Class Methods: 
        + update_vat_rate(cls, new_rate) | Tham số: new_rate | Logic: Cập nhật _vat_rate nếu giá trị nằm trong khoảng 0.0 đến 0.2 (Bẫy 4).
   - Static Methods: 
        + is_valid_table_id(table_id) | Tham số: table_id | Tiện ích: Kiểm tra chuỗi bắt đầu bằng 'TB' và có >= 3 ký tự (Bẫy 1).
===================================================================
"""

class BistroTable:
    # Class attribute: Thuế VAT toàn hệ thống
    _vat_rate = 0.08  

    def __init__(self, table_id, capacity):
        # Tự động chuyển mã bàn thành in hoa (Bẫy 1)
        self.__table_id = table_id.upper()
        self.capacity = capacity
        # Hóa đơn ban đầu luôn bằng 0
        self.__current_bill = 0

    # --- GETTERS ---
    @property
    def table_id(self):
        return self.__table_id

    @property
    def current_bill(self):
        return self.__current_bill

    @property
    def status(self):
        # Tính toán trạng thái động dựa trên hóa đơn
        return "Có khách" if self.__current_bill > 0 else "Đang trống"

    # --- STATIC METHOD (Tiện ích chuẩn hóa dữ liệu) ---
    @staticmethod
    def is_valid_table_id(table_id):
        table_id = table_id.upper()
        # Bắt đầu bằng TB và có tổng độ dài >= 3
        return table_id.startswith("TB") and len(table_id) >= 3

    # --- INSTANCE METHODS (Tương tác với bàn) ---
    def order_dish(self, amount):
        if amount <= 0:
            print("Vui lòng nhập số tiền là một số nguyên dương!")
            return False
        self.__current_bill += amount
        return True

    def cancel_dish(self, amount):
        if amount <= 0:
            print("Vui lòng nhập số tiền là một số nguyên dương!")
            return False
        
        # Bẫy 2: Over-canceling
        if amount > self.__current_bill:
            print("Lỗi: Số tiền giảm trừ vượt quá giá trị hóa đơn hiện tại!")
            return False
            
        self.__current_bill -= amount
        return True

    def checkout(self):
        # Bẫy 3: Thanh toán bàn trống
        if self.__current_bill == 0:
            print("Lỗi: Bàn này hiện đang trống, không có hóa đơn để thanh toán!")
            return None
            
        # Tính toán tổng tiền thực trả
        total_payment = self.__current_bill * (1 + BistroTable._vat_rate)
        # Reset bàn về trạng thái trống
        self.__current_bill = 0
        return total_payment

    # --- CLASS METHOD (Tương tác với hệ thống chung) ---
    @classmethod
    def update_vat_rate(cls, new_rate):
        # Bẫy 4: Validate % thuế suất
        if 0.0 <= new_rate <= 0.2:
            cls._vat_rate = new_rate
            return True
        print("Tỷ lệ thuế không hợp lệ! (Chỉ cho phép từ 0.0 đến 0.2)")
        return False


# ==========================================
# MAIN FLOW (GIAO DIỆN TERMINAL)
# ==========================================
def main():
    # Khởi tạo dữ liệu ban đầu
    table_records = [
        BistroTable("TB01", 4),
        BistroTable("TB02", 2),
        BistroTable("TB03", 8)
    ]

    while True:
        print("\n===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN - RIKKEI BISTRO =====")
        print("1. Hiển thị sơ đồ & Trạng thái bàn ăn")
        print("2. Gọi món mới (Tăng tiền hóa đơn)")
        print("3. Hủy món / Giảm trừ hóa đơn (Sự cố nhà bếp)")
        print("4. Cập nhật thuế suất VAT toàn nhà hàng")
        print("5. Thanh toán hóa đơn & Trả bàn trống")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == '1':
            print("\n--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---")
            for table in table_records:
                print(f"Mã bàn: {table.table_id:<4} | Sức chứa: {table.capacity} người | Tạm tính: {table.current_bill:,.0f}đ | Trạng thái: {table.status}")
            print("-" * 34)

        elif choice == '2':
            print("\n--- GỌI MÓN MỚI ---")
            t_id = input("Nhập mã bàn gọi món: ").strip()
            
            # Validate Bẫy 1
            if not BistroTable.is_valid_table_id(t_id):
                print("Mã bàn không hợp lệ!")
                continue
                
            t_id = t_id.upper()
            target_table = next((t for t in table_records if t.table_id == t_id), None)
            
            if target_table:
                try:
                    amount = int(input("Nhập giá tiền món ăn mới: "))
                    if target_table.order_dish(amount):
                        print(f">> Thành công: Đã ghi nhận món ăn {amount:,.0f}đ vào Bàn '{target_table.table_id}'.")
                        print(f">> Số tiền tạm tính hiện tại của bàn: {target_table.current_bill:,.0f}đ.")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")
            else:
                print("Không tìm thấy bàn này trong hệ thống!")

        elif choice == '3':
            print("\n--- HỦY MÓN / GIẢM TRỪ HÓA ĐƠN ---")
            t_id = input("Nhập mã bàn cần hủy món: ").strip().upper()
            target_table = next((t for t in table_records if t.table_id == t_id), None)
            
            if target_table:
                try:
                    amount = int(input("Nhập giá trị món muốn giảm trừ: "))
                    if target_table.cancel_dish(amount):
                        print(f">> Thành công: Đã giảm trừ {amount:,.0f}đ khỏi Bàn '{target_table.table_id}' do sự cố bếp.")
                        print(f">> Số tiền tạm tính còn lại: {target_table.current_bill:,.0f}đ.")
                        if target_table.current_bill == 0:
                            print(f">> Bàn '{target_table.table_id}' hiện đã chuyển về trạng thái Đang trống.")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")
            else:
                print("Không tìm thấy bàn này trong hệ thống!")

        elif choice == '4':
            print("\n--- CẬP NHẬT THUẾ SUẤT VAT TOÀN NHÀ HÀNG ---")
            # In mức VAT thông qua class attribute
            print(f"[HỆ THỐNG] Thuế suất VAT hiện tại là: {BistroTable._vat_rate * 100:.0f}% ({BistroTable._vat_rate})")
            try:
                new_rate = float(input("Nhập thuế suất VAT mới (ví dụ: 0.1 cho 10%): "))
                if BistroTable.update_vat_rate(new_rate):
                    print(f"\n>> Thông báo: Rikkei Bistro cập nhật thuế suất VAT mới ở mức {new_rate * 100:.0f}% thành công!")
            except ValueError:
                print("Lỗi: Vui lòng nhập số thập phân hợp lệ!")

        elif choice == '5':
            print("\n--- THANH TOÁN HÓA ĐƠN ---")
            t_id = input("Nhập mã bàn thanh toán: ").strip().upper()
            target_table = next((t for t in table_records if t.table_id == t_id), None)
            
            if target_table:
                current_amount = target_table.current_bill
                total_payment = target_table.checkout()
                
                # Nếu total_payment khác None (nghĩa là có bill để tính)
                if total_payment is not None:
                    print(f"\n--- HÓA ĐƠN THANH TOÁN BÀN {target_table.table_id} ---")
                    print(f"Số tiền món ăn: {current_amount:,.0f}đ")
                    print(f"Thuế suất VAT áp dụng: {BistroTable._vat_rate * 100:.0f}%")
                    print(f"Tổng tiền cần thanh toán (gồm thuế): {total_payment:,.0f}đ")
                    print("-" * 35)
                    print(f">> Thanh toán thành công! Bàn '{target_table.table_id}' đã được dọn sạch và chuyển sang trạng thái Đang trống.")
            else:
                print("Không tìm thấy bàn này trong hệ thống!")

        elif choice == '6':
            print("\nCảm ơn bạn đã sử dụng hệ thống điều phối bàn ăn Rikkei Bistro!")
            break

        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn lại!")


if __name__ == "__main__":
    main()