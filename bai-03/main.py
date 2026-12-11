from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    print("\n===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def view_menu(customers):
    print("1. Toàn bộ  2. Một trang 3 khách")
    sub = input("Chọn cách xem: ").strip()
    if sub == "1":
        if customers.head is None:
            print("Danh sách đặt cọc đang trống.")
        else:
            print(customers.to_text())
            print(f"Tổng: {customers.count()} khách")
    elif sub == "2":
        try:
            for pos, code in page(customers, input("Từ vị trí: ")):
                print(f"{pos}. {code}")
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(customers)
        elif choice == "2":
            try:
                code, pos = deposit(customers, input("Mã khách: "))
                print(f"Đã nhận cọc của {code}, vị trí {pos}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                code, pos = prioritize(customers, input("Mã khách: "), input("Vị trí ưu tiên: "))
                print(f"Đã chèn {code} vào vị trí {pos}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            try:
                code, pos = cancel_at(customers, input("Vị trí hủy: "))
                print(f"Đã hủy suất của {code} (vị trí {pos}).")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()