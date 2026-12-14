"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def read_int(prompt):
    """Đọc số nguyên từ bàn phím; trả về None nếu không hợp lệ."""
    raw_text = input(prompt).strip()
    digits = raw_text[1:] if raw_text[:1] in ("+", "-") else raw_text
    if not (digits.isascii() and digits.isdigit()):
        return None
    return int(raw_text)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            limit = read_int("Số giao dịch: ")
            if limit is None or limit <= 0:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
            else:
                for tx in latest_first(txs, limit):
                    print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")
        elif choice == "2":
            content = input("Nội dung: ")
            amount_text = input("Số tiền (âm là tiền ra): ")
            try:
                tx = add_tx(txs, content, amount_text)
                print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            count = read_int("Số phần tử (1-100): ")
            if count is None or not 1 <= count <= 100:
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
            else:
                print("số phần tử | getsizeof (byte)")
                for item_count, byte_size in capacity_steps(count):
                    print(f"{item_count} | {byte_size}")
        elif choice == "4":
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            for size, slow_ms, fast_ms in benchmark(SIZES, number=1):
                print(f"{size} | {slow_ms:.1f} | {fast_ms:.2f}")
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
