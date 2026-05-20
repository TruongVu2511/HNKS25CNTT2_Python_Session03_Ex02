print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên

for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")

    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra điều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else :
        bonus_amount = working_days * 200000
        print("→ Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VND tiền thưởng!")
        print("---------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

# Phân Tích :
# 1. Dò luồng khi nhập working_days = 0:
# Vào if working_days == 0 → in cảnh báo.
# Vẫn chạy tiếp xuống dưới: tính bonus_amount = 0, in “Đã gửi Email: Chúc mừng nhận được 0 VND”.
# 2. Nguyên nhân:
# Phần tính thưởng và gửi email nằm ngoài khối if (không thụt lề vào trong if) nên luôn được thực thi.
# 3. Vấn đề:
# Cấu trúc điều kiện chưa đầy đủ. Chỉ có if mà không có else hoặc cơ chế bỏ qua,
# dẫn đến logic mâu thuẫn (vừa cảnh báo không thưởng, vừa gửi email thưởng).    