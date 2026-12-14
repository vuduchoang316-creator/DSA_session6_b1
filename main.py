"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""

from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần."."""
    for i in range(shelf.size()):
        code, name, qty = shelf.get(i)
        print(f"{i + 1}. {code} | {name} | {qty} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần.")


def _parse_positive_int(raw_qty):
    """Chuyển chuỗi số lượng sang số nguyên dương; nếu sai định dạng hoặc <= 0 thì báo ValueError."""
    text = raw_qty.strip()
    if not text:
        raise ValueError("Số hộp phải là số nguyên dương")
    try:
        value = int(text)
    except ValueError as exc:
        raise ValueError("Số hộp phải là số nguyên dương") from exc
    if value <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return value


def handle_receive(shelf):
    """Chức năng 2: đọc thông tin nhập thuốc, gọi receive() và in kết quả hoặc lỗi."""
    code = input("Mã thuốc: ")
    name = input("Tên thuốc: ")
    raw_qty = input("Số hộp: ")
    try:
        qty = _parse_positive_int(raw_qty)
        action, drug = receive(shelf, code, name, qty)
    except ValueError as exc:
        print(f"Lỗi: {exc}")
        return

    drug_code, _, current_qty = drug
    if action == "cộng":
        print(f"Đã cộng thêm {drug_code}: còn {current_qty} hộp.")
    else:
        print(f"Đã thêm mới {drug_code}: còn {current_qty} hộp.")


def handle_lookup(shelf):
    """Chức năng 3: tra cứu thuốc theo mã và in vị trí cùng số lần so sánh."""
    code = input("Mã thuốc: ")
    index = shelf.find(code)
    if index is None:
        print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
    else:
        _, name, qty = shelf.get(index)
        print(f"Vị trí {index}: {name}, còn {qty} hộp (so sánh {shelf.checks} mã).")


def handle_sell(shelf):
    """Chức năng 4: đọc mã và số hộp cần bán, gọi sell() và in kết quả hoặc lỗi."""
    code = input("Mã thuốc: ")
    raw_qty = input("Số hộp: ")
    try:
        qty = _parse_positive_int(raw_qty)
        drug = sell(shelf, code, qty)
    except ValueError as exc:
        print(f"Lỗi: {exc}")
        return

    drug_code, _, remaining_qty = drug
    print(f"Đã bán {drug_code}: còn {remaining_qty} hộp.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            handle_receive(shelf)
        elif choice == "3":
            handle_lookup(shelf)
        elif choice == "4":
            handle_sell(shelf)
        elif choice == "5":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()