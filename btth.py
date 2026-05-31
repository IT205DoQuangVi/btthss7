raw_input = " nGuYen vAN a ; 2004 "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo mã ID và Email tự động")
    print("4. Thoát chương trình")

    choice = input("\nNhập lựa chọn của bạn (1-4): ").strip()

    if choice not in ["1", "2", "3", "4"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    parts = raw_input.split(";")

    full_name = parts[0].strip()
    birth_year = int(parts[1].strip())

    if choice == "1":
        print("\nChuỗi dữ liệu hiện tại:")
        print(raw_input)

    elif choice == "2":
        normalized_name = full_name.title()

        current_year = 2025
        age = current_year - birth_year

        print("\nKết quả chuẩn hóa dữ liệu:")
        print(f"- Họ và tên: {normalized_name}")
        print(f"- Tuổi hiện tại: {age} tuổi")

    elif choice == "3":
        normalized_name = full_name.title()

        name_parts = normalized_name.split()

        member_id = ""

        for word in name_parts:
            member_id += word[0].upper()

        email = member_id.lower() + "@company.com"

        print("\n===== THẺ THÀNH VIÊN =====")
        print(f"Họ và tên : {normalized_name}")
        print(f"ID        : {member_id}")
        print(f"Email     : {email}")

    else:
        print("Chương trình đã đóng!")
        break