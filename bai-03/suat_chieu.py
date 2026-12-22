"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    error_message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    if not isinstance(text, str):
        raise ValueError(error_message)

    value = text.strip()
    if (len(value) != 5 or value[2] != ":" or
            not (value[:2].isascii() and value[:2].isdigit()) or
            not (value[3:].isascii() and value[3:].isdigit())):
        raise ValueError(error_message)

    hour = int(value[:2])
    minute = int(value[3:])
    if hour < 8 or hour > 23 or minute > 59:
        raise ValueError(error_message)
    return value


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    normalized_code = str(code).strip().upper()
    for show in shows:
        if str(show[0]).strip().casefold() == normalized_code.casefold():
            return show
    raise ValueError(f"Không có suất {normalized_code}")


def _parse_integer(text, error_message):
    """Đổi chuỗi số nguyên ASCII thành int; báo lỗi thống nhất nếu không hợp lệ."""
    if not isinstance(text, str):
        raise ValueError(error_message)

    value = text.strip()
    digits = value[1:] if value[:1] in ("+", "-") else value
    if not digits or not digits.isascii() or not digits.isdigit():
        raise ValueError(error_message)
    return int(value)


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    normalized_code = str(code).strip().upper()
    if not normalized_code or any(
            str(show[0]).strip().casefold() == normalized_code.casefold()
            for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {normalized_code}")

    if not isinstance(film, str) or not film.strip():
        raise ValueError("Tên phim không được để trống")
    normalized_film = film.strip()
    normalized_time = check_time(time_text)
    seats = _parse_integer(
        seats_text, "Số ghế phải là số nguyên từ 0 đến 200")
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([normalized_code, normalized_film, normalized_time, seats])
    return normalized_code


def _comes_before(show_a, show_b, mode):
    """Cho biết suất a có đứng trước suất b theo tiêu chí đã chọn hay không."""
    if mode == "gio":
        if show_a[2] != show_b[2]:
            return show_a[2] < show_b[2]
    elif mode == "ghe":
        if show_a[3] != show_b[3]:
            return show_a[3] > show_b[3]
    else:
        raise ValueError("Kiểu sắp xếp không hợp lệ")
    return str(show_a[0]).casefold() < str(show_b[0]).casefold()


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Kiểu sắp xếp không hợp lệ")

    rows = [show[:] for show in shows]
    if not rows:
        return rows, 0

    passes = 0
    while True:
        swapped = False
        for index in range(len(rows) - 1):
            if _comes_before(rows[index + 1], rows[index], mode):
                rows[index], rows[index + 1] = rows[index + 1], rows[index]
                swapped = True
        passes += 1
        if not swapped:
            break
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    quantity = _parse_integer(qty_text, "Số vé phải từ 1 đến 10")
    if quantity < 1 or quantity > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if quantity > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= quantity
    return show[3]
