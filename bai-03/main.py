"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            print("Tạm biệt!")
            return

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            try:
                mode_choice = input("Xếp theo (1-2): ").strip()
                if mode_choice not in ("1", "2"):
                    print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                    continue
                mode = "gio" if mode_choice == "1" else "ghe"
                rows, passes = sort_shows(shows, mode)
                for code, film, time_text, seats in rows:
                    seat_text = "Hết vé" if seats == 0 else f"{seats} ghế trống"
                    print(f"{code} | {time_text} | {film} | {seat_text}")
                print(f"(xếp xong sau {passes} lượt)")
            except EOFError:
                print("Tạm biệt!")
                return
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            try:
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                time_text = input("Giờ chiếu (HH:MM): ")
                seats_text = input("Số ghế trống: ")
                added_code = add_show(shows, code, film, time_text, seats_text)
                print(f"Đã thêm suất {added_code}")
            except EOFError:
                print("Tạm biệt!")
                return
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                code = input("Mã suất: ")
                quantity = input("Số vé: ")
                remaining = book(shows, code, quantity)
                print(f"Đặt vé thành công. Còn {remaining} ghế")
            except EOFError:
                print("Tạm biệt!")
                return
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
