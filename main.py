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


shelf = make_shelf()

def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    for i in range(shelf.size()):
        code,name,qty = shelf.get(i)
        print(f'{i+1}.{code:<5}|{name:<10}|{qty}')
    print(f'Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần.')



def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    while True:
        show_menu()
        choice  = input('Nhập lựa chọn: ')
        if choice == '1':
            show_shelf(shelf)
        elif choice == '2':
            receive(shelf)
        elif choice == '3':
            code = input('Nhập mã thuốc cần tra cứu: ')
            index = shelf.find(code)
            if index is None:
                print(f"Không tìm thấy thuốc,số lần kiểm tra : {shelf.checks}")
            else:
                print(f"Tìm thấy thuốc {shelf.get(index)} , số lượt kiểm tra : {shelf.checks}")
        elif choice == '4':
            sell(shelf)
        elif choice == '5':
            print('Thoát chương trình.')
            break
        else:
            print("Lựa chọn không hợp lệ , vui lòng chọn lại từ 1-5.")
                


if __name__ == "__main__":

    main()
