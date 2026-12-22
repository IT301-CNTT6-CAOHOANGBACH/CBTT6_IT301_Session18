# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input và Output

Mỗi suất chiếu được lưu dưới dạng `[mã, tên phim, giờ HH:MM, số ghế trống]`.
Mã được chuẩn hóa thành chữ hoa khi thêm và tìm kiếm không phân biệt hoa
thường. Danh sách gốc giữ thứ tự đã thêm, trừ khi một lần đặt vé cập nhật số
ghế của suất tương ứng.

| Chức năng | Input | Output khi thành công | Trường hợp lỗi |
|---|---|---|---|
| Xem theo giờ | Chọn `1` ở menu phụ | Danh sách giờ tăng dần, ghế 0 in `Hết vé`; cuối danh sách có số lượt | Chọn khác `1` hoặc `2`: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Xem theo ghế | Chọn `2` ở menu phụ | Ghế trống giảm dần, cùng số ghế thì mã tăng dần; cuối danh sách có số lượt | Như chức năng xem theo giờ |
| Thêm suất | Mã, tên phim, giờ, ghế | `Đã thêm suất <mã>`; suất mới được thêm cuối lịch | Mã trống/trùng, tên rỗng, giờ sai, hoặc ghế không phải số nguyên 0–200 |
| Đặt vé | Mã suất và số vé | `Đặt vé thành công. Còn <k> ghế`; số ghế được cập nhật | Mã không tồn tại; số vé không phải số nguyên 1–10; số vé lớn hơn ghế còn lại |
| Thoát | Chọn `4` | `Tạm biệt!` | Lựa chọn chính ngoài 1–4 được báo và quay lại menu |

Thông báo lỗi nghiệp vụ được in với tiền tố `Lỗi: `:

- `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`
- `Lỗi: Mã suất trống hoặc đã có: <mã>`
- `Lỗi: Tên phim không được để trống`
- `Lỗi: Số ghế phải là số nguyên từ 0 đến 200`
- `Lỗi: Số vé phải từ 1 đến 10`
- `Lỗi: Suất <mã> chỉ còn <k> ghế`
- `Lỗi: Không có suất <mã>`

Giờ được kiểm tra cả cấu trúc lẫn giá trị: phải có đúng 5 ký tự, hai chữ số,
dấu `:` ở giữa, phút từ 00 đến 59 và giờ từ 08 đến 23. Vì vậy các giá trị
`07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ và chuỗi rỗng đều bị từ chối.
Số ghế và số vé nhận chuỗi biểu diễn số nguyên ASCII; số thập phân, chữ,
chuỗi rỗng và giá trị ngoài giới hạn đều bị từ chối. Các hàm nghiệp vụ kiểm
tra đủ dữ liệu trước khi thêm hoặc thay đổi số ghế, nên lỗi không làm đổi lịch.

## 2. Luồng hoạt động

```text
Tạo lịch mẫu
Lặp:
    In menu chính và nhận lựa chọn
    Nếu chọn 1:
        In menu phụ và nhận kiểu xếp
        Nếu kiểu xếp không phải 1 hoặc 2: báo lỗi
        Nếu hợp lệ: xếp bản sao, in từng suất và số lượt
    Nếu chọn 2:
        Nhận mã, tên phim, giờ, số ghế
        Kiểm tra toàn bộ dữ liệu; hợp lệ thì thêm, sai thì in lỗi
    Nếu chọn 3:
        Nhận mã và số vé
        Tìm suất, kiểm tra số vé và số ghế; hợp lệ thì cập nhật
    Nếu chọn 4: in lời chào và kết thúc
    Nếu lựa chọn khác: báo lỗi và lặp lại menu
```

`find_show` tìm mã không phân biệt hoa thường. Các thao tác thêm và đặt vé
không gọi `input()` hoặc `print()`: chúng nhận tham số, trả kết quả hoặc ném
`ValueError` với nội dung lỗi cụ thể để giao diện CLI hiển thị.

## 3. Quy tắc xác định suất a đứng trước suất b

- **Theo giờ (`gio`):** giờ của a nhỏ hơn giờ của b thì a đứng trước. Nếu giờ
  bằng nhau, mã suất tăng dần quyết định thứ tự.
- **Theo ghế (`ghe`):** số ghế trống của a lớn hơn số ghế của b thì a đứng
  trước. Nếu số ghế bằng nhau, mã suất tăng dần quyết định thứ tự.
- Mã suất được so sánh không phân biệt hoa thường. Các mã mẫu có cùng định
  dạng chữ và số nên thứ tự mã tăng dần cũng là thứ tự từ điển.

Hàm so sánh chỉ xác định quan hệ thứ tự. Khi cặp liền kề đang đứng ngược thứ
tự, thuật toán đổi chỗ chúng.

## 4. Bubble Sort có cờ dừng sớm

### Các bước

1. Tạo bản sao từng dòng của lịch để việc xem không thay đổi lịch gốc.
2. Bắt đầu một lượt và đặt cờ `swapped = False`.
3. Đi qua từng cặp liền kề. Nếu suất sau phải đứng trước suất trước thì đổi
   chỗ và đặt cờ thành `True`.
4. Tăng bộ đếm lượt sau khi đi hết các cặp.
5. Nếu cờ vẫn `False`, không có cặp nào cần đổi chỗ; lịch đã có thứ tự và
   thuật toán dừng. Nếu cờ `True`, bắt đầu lượt tiếp theo.
6. Với danh sách rỗng, không có lượt nào; trả về `([], 0)`.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo bản sao danh sách]
    B --> C{Danh sách rỗng?}
    C -- Có --> D[Trả danh sách và 0 lượt]
    C -- Không --> E[Đếm lượt; đặt cờ swapped = False]
    E --> F{Còn cặp liền kề?}
    F -- Có --> G{Cặp đang ngược thứ tự?}
    G -- Có --> H[Đổi chỗ; swapped = True]
    G -- Không --> F
    H --> F
    F -- Hết cặp --> I[Tăng số lượt]
    I --> J{swapped?}
    J -- Có --> E
    J -- Không --> K[Trả danh sách đã xếp và số lượt]
    D --> L([Kết thúc])
    K --> L
```

### Chạy tay: xếp 5 suất mẫu theo giờ

Thứ tự ban đầu:

`S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)`

| Lượt | Các thay đổi đáng chú ý | Danh sách sau lượt | Cờ đổi chỗ |
|---|---|---|---|
| 1 | S1 đổi với S2, S3, S4 | `S2, S3, S4, S1, S5` | `True` |
| 2 | S3 đổi với S4 | `S2, S4, S3, S1, S5` | `True` |
| 3 | Không có cặp nào ngược thứ tự | `S2, S4, S3, S1, S5` | `False` |

Lượt 3 không đổi chỗ nhưng vẫn cần chạy: trước khi kiểm tra toàn bộ cặp ở
lượt đó, thuật toán chưa thể biết liệu lượt 2 đã đưa mọi phần tử về đúng chỗ
hay chưa. Chỉ khi kiểm tra xong mà cờ vẫn `False` mới xác nhận danh sách đã
có thứ tự. Vì vậy lịch mẫu cần 3 lượt. Lịch đã xếp sẵn cần 1 lượt để kiểm tra
và xác nhận không cần đổi chỗ; lịch chỉ lệch một cặp liền kề cần 1 lượt để
sửa và lượt thứ 2 để xác nhận.

Số lượt chỉ tăng một lần sau khi hoàn tất việc kiểm tra tất cả các cặp của
một lượt. Do đó lượt xác nhận không đổi chỗ vẫn được tính; danh sách rỗng
không bắt đầu lượt nào và có kết quả 0 lượt.
