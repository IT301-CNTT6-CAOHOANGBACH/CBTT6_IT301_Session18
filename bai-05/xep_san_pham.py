"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import re
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    normalized_code = code.strip().upper()
    if re.fullmatch(r"DMX\d{3}", normalized_code) is None:
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    if any(product[0].strip().upper() == normalized_code for product in products):
        raise ValueError("Mã đã có: " + normalized_code)

    normalized_name = name.strip()
    if not normalized_name:
        raise ValueError("Tên sản phẩm không được để trống")

    try:
        price_text = price_text.strip()
        if not price_text or not price_text.isdigit():
            raise ValueError
        price = int(price_text)
    except (AttributeError, ValueError):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    if not 10 <= price <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    # Chỉ thêm sau khi toàn bộ dữ liệu đã qua kiểm tra.
    products.append([normalized_code, normalized_name, price])
    return normalized_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    # Sao chép cả từng dòng để không thuật toán nào làm đổi dữ liệu gốc.
    rows = [product[:] for product in products]
    comparisons = 0

    def comes_before(left, right):
        return (left[2], left[0].upper()) < (right[2], right[0].upper())

    if algorithm == "selection":
        for start in range(len(rows) - 1):
            minimum = start
            for index in range(start + 1, len(rows)):
                comparisons += 1
                if comes_before(rows[index], rows[minimum]):
                    minimum = index
            if minimum != start:
                rows[start], rows[minimum] = rows[minimum], rows[start]

    elif algorithm == "bubble":
        end = len(rows) - 1
        while end > 0:
            swapped = False
            for index in range(end):
                comparisons += 1
                if comes_before(rows[index + 1], rows[index]):
                    rows[index], rows[index + 1] = rows[index + 1], rows[index]
                    swapped = True
            if not swapped:
                break
            end -= 1

    else:
        for index in range(1, len(rows)):
            current = rows[index]
            position = index
            while position > 0:
                comparisons += 1
                if not comes_before(current, rows[position - 1]):
                    break
                rows[position] = rows[position - 1]
                position -= 1
            rows[position] = current

    return rows, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    results = []

    for size in sizes:
        # Tạo bộ dữ liệu một lần, trước khi bắt đầu đo từng thuật toán.
        products = [
            ["DMX%03d" % rng.randrange(1000), "Sản phẩm %d" % index,
             rng.randint(10, 100000)]
            for index in range(size)
        ]
        elapsed_ms = []
        for algorithm in ALGORITHMS:
            seconds = timeit.timeit(
                lambda algorithm=algorithm: sort_products(products, algorithm),
                number=1,
            )
            elapsed_ms.append(seconds * 1000)
        results.append((size, elapsed_ms[0], elapsed_ms[1], elapsed_ms[2]))

    return results
