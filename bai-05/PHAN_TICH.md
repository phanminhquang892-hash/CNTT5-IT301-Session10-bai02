# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem hàng đợi | Không | Danh sách và số yêu cầu đang chờ | Hàng trống có 0 yêu cầu |
| Gửi yêu cầu | SĐT và số tiền (chuỗi) | Đã nhận YC00005: 300.000đ | Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0 hoặc Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000 |
| Xử lý | k (chuỗi) | Mã và số tiền đã xử lý | Lỗi: Số yêu cầu phải là số nguyên dương hoặc Lỗi: Không có yêu cầu đang chờ |
| Đo | Không | Bảng thời gian và bộ nhớ | Không |
| Thoát | Không | MoMo cảm ơn bạn! | Không |

Nếu k lớn hơn số yêu cầu thì xử lý hết hàng đợi

Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5

## 2. Luồng chương trình

- Khởi tạo 4 yêu cầu mẫu và in menu
- Nhập lựa chọn, kiểm tra dữ liệu
- Gửi yêu cầu bằng append, xử lý bằng popleft theo FIFO
- Nếu có lỗi thì thông báo và quay lại menu
- Chọn 5 để kết thúc

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | O(n) | O(n²) |
| LinkedQueue | O(1) | O(n) |
| deque.popleft | O(1) | O(n) |

Máy cá nhân: MacBook Pro M1, macOS ARM64

Số đo tham khảo từ môi trường kiểm thử Python 3.13.5, chưa đo trên máy cá nhân

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---:|---:|---:|
| 20.000 | 20.446 | 2.066 | 0.478 |
| 40.000 | 78.873 | 5.272 | 1.094 |
| 80.000 | 344.538 | 8.892 | 2.236 |

Khi n gấp đôi, list tăng 3,86 và 4,37 lần, LinkedQueue tăng 2,55 và 1,69 lần, deque tăng 2,29 và 2,04 lần
Chỉ đo thời gian lấy phần tử, không tính thời gian tạo hàng đợi

## 4. Bộ nhớ

Với 80.000 phần tử, list dùng 640056 byte, deque dùng 660760 byte trong môi trường kiểm thử
Số đo chỉ tính cấu trúc chứa, không tính các số nguyên bên trong

LinkedQueue cần thêm node và con trỏ cho mỗi phần tử, phải tự quản lý head và tail nên khó bảo trì hơn deque

## 5. Kết luận

Chọn deque vì thêm cuối và lấy đầu đều O(1), chạy nhanh hơn trong lần đo và dễ sử dụng hơn LinkedQueue
Chạy chức năng 4 trên MacBook để lấy số đo thực tế của máy cá nhân và cập nhật bảng
