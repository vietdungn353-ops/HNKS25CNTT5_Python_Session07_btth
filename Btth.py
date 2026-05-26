raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    choice = input("""
    ==== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuan hoa Ho ten va tinh Tuổi
    3. Tao Ma ID va Email tự đong
    4. Thoat chuong trình
    ====================================
    Nhập lựa chọn của bạn (1-4):
    """)
    if choice.isdigit():
        choice = int(choice)
        match choice:
            case 1:
                print(raw_input)
            case 2:
                full_name = raw_input.split(";")[0].strip().title()
                age = int(raw_input.split(";")[1].strip())
                print(f"""
                    [KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:
                    - Họ và tên: {full_name}
                    - Tuổi hiện tại: {2026 - age}
                """)
            case 3:
                full_name = raw_input.split(";")[0].strip().title()
                parts = raw_input.split(";")[0].strip().lower().split(" ")
                end_age = raw_input.split(";")[1].strip()[-2:]
                user_id = parts[-1].upper() + end_age
                email = parts[0][0] + parts[1][0] + parts[-1] + "@company.com"

                print(f"""
                ===========================================
                            THẺ THÀNH VIÊN MỚI
                ===========================================
                Họ và tên: {full_name}
                Mã ID: {user_id}
                Email: {email}
                """)

            case 4:
                print("Chương trình đã dừng!")
                break
            case _:
                print("Vui lòng nhập lựa chọn từ (1-4)")
    else: 
        print("Dữ liệu không hợp lệ. Vui lòng nhập số nguyên !!!")