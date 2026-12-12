# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                       | Kết quả in ra khi hợp lệ                                                                                                                                                                             | Thông báo trong các bẫy                                                                                                |
| ----------- | --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| 1           | List danh sách thuốc                        | Hiển thị danh sách thuốc , đã lưu size/capacity và đã sao chép copies lần                                                                                                                    | Nếu danh sách rỗng , trả về thông báo không có , các ô trống k phải thuốc thì trả ra số lượng ô thuốc |
| 2           | Nhập mã str và số lựogn thuốc(int)      | Nếu mà mã trùng , thid gửi về tên mã thuốc và số lượng , sau đó công thêm số thuốc vào rồi trả thông báod tuonhw tự , nếu là mã mới thì thực hiện thêm vào cuối bảng | Nếu mã lỗi , không hợp lệ trả thông báo lỗi , số lượng thuốc âm trả thông báo lỗi                       |
| 3           | Nhập vào mã thuốc cần tra cứu           | Trả về mã thuốc và số lượng thuốc                                                                                                                                                               | Không tìm thấy mã ,                                                                                                    |
| 4           | Nhập vào mã thuốc , số lượng cần bán | Trừ tồn kho , số lượng đã bán                                                                                                                                                                    | Khi mà số lượng tồn nhỏ hơn số lượng cần bán thì báo lỗi                                                    |

## 2. Luồng chương trình

Lựa chọn từ menu:

+ chức năng 1 :
  + Thực hiện lấy toàn bộ thông tin danh sách của mảng thuốc , sau  in ra toàn bộ các phần tử thuốc trong mảng
  + Nếu mảng rỗng trả về thông báo danh sách thuốc trống
+ Chức năng 2:
  + Nhập mã thuốc và số lượng thuốc cần nhập
  + Chương trình chia làm 2 luồng xử lý
    + Luồng 1 : nếu mã thuốc đã tồn tại thì báo ra mã và số lượng , sau đó cộng thêm số lượng thuốc thêm vào mã thuốc đó
    + Luồng 2: Mã thuốc mới thì thêm vào cuối danh sách bao gồm mã thuốc và số lượng , sau đó trả ra thông báo.
+ Chức năng 3:
  + Nhập mã thuốc cần tra cứu
  + CCó2 luồng hoạt động :
    + Nếu tìm thấy mã trả ra chi tiết của loại thuốc
    + Nếu mã không được tìm thấy trả về thông báo như các trường hợp lỗi
+ Chức năng 4:
  + Nhập mã thuốc , số thuốc cần bán
  + Có 2 luồng hoạt động:
    + Mã thuốc đúng : sẽ trừ tồn số thuốc đó
    + Mã sai : Trả về thông báo lỗi

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Số lần | size | capacity | copies |
| -------- | ---- | -------- | ------ |
| 1        | 1    | 2        | 1      |
| 2        | 2    | 2        | 0      |
| 3        | 3    | 4        | 2      |
| 4        | 4    | 4        | 0      |
| 5        | 5    | 8        | 4      |
| 6        | 6    | 8        | 0      |
| 7        | 7    | 8        | 0      |
| 8        | 8    | 8        | 0      |
| 9        | 9    | 16       | 8      |

Tổng số lần chép khi thêm n thuốc:

Tổng số n chép khi thêm n thuốc sẽ bằng số capacity -1

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
| Duyệt mảng | O(n) | Phải duyệt qua các phần tử , với mức xấu nhất là O(n) |
| --------- | ----- | ------ |
