"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
    algorithm_options = {
        "1": "selection",
        "2": "bubble",
        "3": "insertion",
    }

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            return

        if choice == "1":
            print("1. Selection sort")
            print("2. Bubble sort")
            print("3. Insertion sort")
            try:
                algorithm_choice = input("Chọn thuật toán (1-3): ").strip()
            except EOFError:
                return

            algorithm = algorithm_options.get(algorithm_choice)
            if algorithm is None:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                continue

            rows, comparisons = sort_products(products, algorithm)
            for code, name, price in rows:
                print(f"{code} | {name} | {price} nghìn")
            print(f"Số phép so sánh: {comparisons}")

        elif choice == "2":
            try:
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (nghìn đồng): ")
            except EOFError:
                return

            try:
                added_code = add_product(products, code, name, price_text)
                print(f"Đã thêm {added_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for size, selection_ms, bubble_ms, insertion_ms in bench([500, 1000, 2000]):
                print(
                    f"{size} | {selection_ms:.1f} | "
                    f"{bubble_ms:.1f} | {insertion_ms:.1f}"
                )

        elif choice == "4":
            print("Tạm biệt!")
            return

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
