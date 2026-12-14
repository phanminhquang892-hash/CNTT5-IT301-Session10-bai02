"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                for code, phone, amount in queue.requests:
                    print(f"{code} | {phone} | {money(amount)}")
                print(f"Đang chờ: {len(queue.requests)} yêu cầu")
            elif choice == "2":
                phone = input("Số điện thoại: ")
                amount = input("Số tiền: ")
                code, phone, amount = submit(queue, phone, amount)
                print(f"Đã nhận {code}: {money(amount)}.")
            elif choice == "3":
                k = input("Số yêu cầu: ")
                for code, phone, amount in process(queue, k):
                    print(f"Đã xử lý {code}: {money(amount)}")
            elif choice == "4":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, a, b, c in bench_drain(SIZES):
                    print(f"{n} | {a:.3f} | {b:.3f} | {c:.3f}")
                a, b = memory_report(80000)
                print(f"80000 phần tử: list {a} byte, deque {b} byte")
            elif choice == "5":
                print("MoMo cảm ơn bạn!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
