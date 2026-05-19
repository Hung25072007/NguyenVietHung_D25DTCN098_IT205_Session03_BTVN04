print("----HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI----")
while True:
    employee_count  = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if (employee_count  <= 0):
        print("[LỖI] Số lượng không hợp lệ ! Vui lòng nhập một con số lớn hơn 0")
        continue
    print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp pháp tài sản cho {employee_count} nhân viên mới !")
    break