"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            raw_id = input("Mã người dùng: ")
            try:
                user = add_turn(turns, raw_id)
                print(f"Đã ghi lượt của {user:06d}. Tổng {len(turns)} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            print("1. Giải pháp 1  2. Giải pháp 2")
            sub_choice = input("Chọn giải pháp: ").strip()
            if sub_choice == "1":
                players = unique_v1(turns)
            elif sub_choice == "2":
                players = unique_v2(turns)
            else:
                print("Lựa chọn không hợp lệ.")
                continue
            preview = ", ".join(f"{user:06d}" for user in players[:10])
            print(f"{len(players)} người chơi: {preview}")
        elif choice == "3":
            raw_id = input("Mã người dùng: ").strip()
            if not (raw_id.isascii() and raw_id.isdigit()):
                print("Lỗi: Mã người dùng phải là số từ 0 đến 999999")
                continue
            user = int(raw_id)
            if user < 0 or user > 999999:
                print("Lỗi: Mã người dùng phải là số từ 0 đến 999999")
                continue
            total = count_turns(turns, user)
            print(f"{user:06d} đã lắc {total} lượt.")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms1, ms2 in benchmark(SIZES):
                print(f"{n} | {ms1:.1f} | {ms2:.1f}")
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
