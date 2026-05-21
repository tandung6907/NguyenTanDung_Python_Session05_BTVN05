# Menu gồm 3 chức năng:
#   1. Nhập dữ liệu và xem báo cáo thống kê
#   2. Xem hướng dẫn sử dụng
#   3. Thoát chương trình
#
# Thuật toán chức năng 1:
#   - Nhập số chi nhánh, số lớp mỗi chi nhánh, số học viên từng lớp
#   - Xử lý trực tiếp trong quá trình nhập:
#       + Tính tổng học viên từng chi nhánh
#       + Theo dõi chi nhánh có tổng cao nhất
#       + Ghi nhận các lớp có sĩ số < 10


def show_guide():
    """Chức năng 2: Hiển thị hướng dẫn sử dụng"""
    print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
    print("- Chức năng 1: Nhập số chi nhánh, số lớp mỗi chi nhánh và số học viên từng lớp.")
    print("- Hệ thống tự động tính tổng học viên từng chi nhánh.")
    print("- Báo cáo hiển thị chi nhánh có học viên cao nhất và các lớp có sĩ số dưới 10.")
    print("- Số học viên không được là số âm.")


def collect_data():
    """Chức năng 1: Nhập dữ liệu và xem báo cáo thống kê"""
    branch_count = int(input("\nNhập số lượng chi nhánh: "))

    branch_totals = []   # Lưu tổng học viên từng chi nhánh
    low_classes = []     # Lưu các lớp có sĩ số < 10: (chi_nhánh, lớp, số_hv)

    for branch in range(1, branch_count + 1):
        class_count = int(input(f"\nNhập số lớp học của chi nhánh {branch}: "))
        branch_total = 0

        for class_num in range(1, class_count + 1):
            # Bẫy 1: nhập lại nếu số học viên âm
            while True:
                student_count = int(input(f"  Số học viên lớp {class_num} (Chi nhánh {branch}): "))
                if student_count >= 0:
                    break
                print("  Số học viên không hợp lệ. Vui lòng nhập lại.")

            branch_total += student_count

            # Ghi nhận lớp có sĩ số thấp
            if student_count < 10:
                low_classes.append((branch, class_num, student_count))

        print(f"  => Tổng học viên chi nhánh {branch}: {branch_total}")
        branch_totals.append(branch_total)

    # --- BÁO CÁO THỐNG KÊ ---
    print("\n===== BÁO CÁO THỐNG KÊ =====")

    # Chi nhánh có tổng học viên cao nhất
    max_total = max(branch_totals)
    max_branch = branch_totals.index(max_total) + 1
    print(f"Chi nhánh có tổng học viên cao nhất: Chi nhánh {max_branch} ({max_total} học viên)")

    # Danh sách lớp có sĩ số dưới 10
    if low_classes:
        print("\nCác lớp có sĩ số dưới 10 học viên:")
        for branch, class_num, count in low_classes:
            print(f"  - Chi nhánh {branch}, Lớp {class_num}: {count} học viên")
    else:
        # Bẫy 3: không có lớp nào dưới 10 học viên
        print("\nKhông có lớp nào có sĩ số dưới 10 học viên.")

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        collect_data()
    elif choice == "2":
        show_guide()
    elif choice == "3":
        print("Thoát chương trình")
        break
    else:
        # Bẫy 2: lựa chọn menu không hợp lệ -> yêu cầu nhập lại
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại (1, 2 hoặc 3).")