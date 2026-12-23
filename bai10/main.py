
"""Chương trình menu dòng lệnh báo cáo bán chạy FPT Shop. Chạy: python main.py"""
from ban_chay import make_sales, sales_report, add_sale, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - MẪU MÁY BÁN CHẠY =====")
    print("1. Xem báo cáo bán chạy")
    print("2. Thêm dòng bán")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def main():
    """Vòng lặp menu dùng sales_report (bản mới)."""
    sales = make_sales()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            report = sales_report(sales)

            if not report:
                print("Chưa có dòng bán")
            else:
                for line in report:
                    print(line)

        elif choice == "2":
            model = input("Mã mẫu máy: ")
            qty = input("Số lượng: ")

            line_number = add_sale(sales, model, qty)
            print("Đã thêm dòng %d" % line_number)

        elif choice == "3":
            print("n | bản cũ (ms) | bản mới (ms)")
            rows = benchmark()

            for n, old_time, new_time in rows:
                print("%d | %.1f | %.1f" % (n, old_time, new_time))

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
