"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    price_text = str(text).strip()
    digits = price_text[1:] if price_text[:1] in ("+", "-") else price_text
    if not digits.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    try:
        price = int(price_text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    normalized_name = name.strip().casefold()
    for index, (item_name, _price) in enumerate(items):
        if item_name.strip().casefold() == normalized_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    normalized_name = name.strip()
    if not normalized_name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, normalized_name) != -1:
        raise ValueError("Mặt hàng đã có: " + normalized_name)

    price = check_price(price_text)
    items.append([normalized_name, price])
    return normalized_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    normalized_name = name.strip()
    if not normalized_name:
        raise ValueError("Tên mặt hàng không được để trống")

    index = find_index(items, normalized_name)
    if index == -1:
        raise ValueError("Không có mặt hàng " + normalized_name)

    price = check_price(price_text)
    item_name = items[index][0]
    old_price = items[index][1]
    items[index][1] = price
    return item_name, old_price, price


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    # Sao chép cả từng cặp để kết quả không chia sẻ phần tử với bảng gốc.
    result = [[name, price] for name, price in items]
    for start in range(len(result) - 1):
        minimum_index = start
        for index in range(start + 1, len(result)):
            current = result[index]
            minimum = result[minimum_index]
            if (current[1], current[0].casefold()) < (minimum[1], minimum[0].casefold()):
                minimum_index = index
        if minimum_index != start:
            result[start], result[minimum_index] = result[minimum_index], result[start]
    return result


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    maximum = len(items)
    value_text = str(k_text).strip()
    digits = value_text[1:] if value_text[:1] in ("+", "-") else value_text
    if not digits.isdigit():
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(maximum))

    try:
        count = int(value_text)
    except ValueError:
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(maximum))
    if count < 1 or count > maximum:
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(maximum))
    return sort_by_price(items)[:count]
