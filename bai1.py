raw_input = "   nGuyen vaN aN  ;  2004   "

while True:

    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 4:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:

        print("\n===== DỮ LIỆU GỐC =====")
        print(raw_input)

    elif choice == 2:

        parts = raw_input.split(";")

        full_name = parts[0].strip().title()
        birth_year = parts[1].strip()

        age = 2026 - int(birth_year)

        print("\n===== THÔNG TIN THÀNH VIÊN =====")
        print(f"Họ tên   : {full_name}")
        print(f"Năm sinh : {birth_year}")
        print(f"Tuổi     : {age}")

    elif choice == 3:

        parts = raw_input.split(";")

        full_name = parts[0].strip().title()
        birth_year = parts[1].strip()

        name_parts = full_name.split()

        first_name = name_parts[0]
        middle_name = name_parts[1]
        last_name = name_parts[2]

        email = (
            first_name[0].lower()
            + middle_name[0].lower()
            + last_name.lower()
            + "@company.com"
        )

        member_id = (
            last_name.upper()
            + birth_year[-2:]
        )

        print("\n===================================")
        print("         THẺ THÀNH VIÊN")
        print("===================================")
        print(f"{'Họ tên':<12}: {full_name}")
        print(f"{'Email':<12}: {email}")
        print(f"{'Mã ID':<12}: {member_id}")
        print("===================================")

    elif choice == 4:
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break