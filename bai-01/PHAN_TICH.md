# Phân tích và thiết kế: Bách Hóa Xanh Price Board CLI

## 1. Dữ liệu và quy tắc chung

Mỗi mặt hàng được biểu diễn bởi một cặp `[tên, giá]`. `make_items()` tạo năm mặt hàng ban đầu theo thứ tự nhập: Cải ngọt (18.000), Cà chua (25.000), Hành lá (8.000), Khoai tây (32.000), Cà rốt (22.000) đồng/kg.

Tên được bỏ khoảng trắng ở hai đầu và so sánh không phân biệt chữ hoa, chữ thường. Tên sau khi bỏ khoảng trắng không được rỗng hoặc trùng. Giá phải là số nguyên từ 1.000 đến 500.000 đồng/kg. Bảng hiển thị tăng dần theo giá; nếu bằng giá thì tên tăng dần.

## 2. Input / Output của từng chức năng

| Chức năng | Input | Output khi thành công | Trường hợp sai |
|---|---|---|---|
| 1. Xem bảng giá | Không có | In tất cả mặt hàng theo giá tăng dần, cùng giá theo tên | Không có mặt hàng thì không in dòng nào; dữ liệu gốc không bị sắp xếp lại |
| 2. Thêm mặt hàng | Tên và giá dạng văn bản | Thêm vào cuối bảng gốc; in `Đã thêm <tên>` | Tên trống: `Lỗi: Tên mặt hàng không được để trống`; tên trùng: `Lỗi: Mặt hàng đã có: <tên>`; giá sai: `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 3. Đổi giá | Tên và giá mới dạng văn bản | Cập nhật đúng mặt hàng; in tên, giá cũ và giá mới | Tên trống báo lỗi tên; không tìm thấy: `Lỗi: Không có mặt hàng <tên>`; giá không hợp lệ báo lỗi giá |
| 4. Xem k món rẻ nhất | k dạng văn bản | In k món đầu tiên của bảng đã xếp | Nếu k không phải số nguyên trong khoảng 1 đến số mặt hàng hiện có: `Lỗi: Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | Lựa chọn 5 | In `Đang có <n> mặt hàng. Tạm biệt!` rồi kết thúc | Lựa chọn menu khác 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Khoảng trắng đầu/cuối ở tên được bỏ trước khi thêm, tìm hoặc đổi giá. Tên được kiểm tra trùng không phân biệt hoa thường, ví dụ `hành lá` trùng `Hành lá`. Giá âm, nhỏ hơn 1.000, lớn hơn 500.000, thập phân, chữ hoặc chuỗi rỗng đều bị từ chối. Các lỗi này không cập nhật bảng. Việc nhập thiếu dữ liệu (đóng luồng nhập) kết thúc CLI gọn, không tạo traceback.

## 3. Luồng hoạt động

1. Tạo bảng mặt hàng mẫu bằng `make_items()`.
2. In menu và nhận lựa chọn.
3. Với lựa chọn 1, tạo bản sao đã sắp xếp rồi hiển thị.
4. Với lựa chọn 2, chuẩn hóa tên, kiểm tra rỗng và trùng, kiểm tra giá, sau đó mới thêm.
5. Với lựa chọn 3, tìm mặt hàng trước, kiểm tra giá mới, sau đó mới cập nhật.
6. Với lựa chọn 4, kiểm tra k nằm trong khoảng hợp lệ, sắp xếp bản sao và hiển thị k dòng đầu.
7. Với lựa chọn không hợp lệ, in thông báo và quay lại menu. Lựa chọn 5 in số mặt hàng rồi kết thúc.

Mã giả cho thao tác thêm và đổi giá:

```text
THÊM(tên, giá):
    bỏ khoảng trắng hai đầu tên
    nếu tên rỗng hoặc đã có (không phân biệt hoa thường): báo lỗi
    kiểm tra giá là số nguyên trong giới hạn
    thêm [tên, giá] vào cuối danh sách

ĐỔI_GIÁ(tên, giá_mới):
    chuẩn hóa tên
    tìm tên không phân biệt hoa thường; nếu không có: báo lỗi
    kiểm tra giá_mới
    lưu giá cũ, cập nhật giá, trả về tên và hai mức giá
```

## 4. Selection Sort trên bản sao

Selection Sort chia dãy thành phần đầu đã xếp và phần còn lại chưa xếp. Ở mỗi lượt, thuật toán tìm phần tử nhỏ nhất trong phần chưa xếp rồi đổi nó với phần tử đầu tiên của phần đó. So sánh theo cặp khóa `(giá, tên không phân biệt hoa thường)`.

### Các bước thuật toán

- **B1.** Tạo danh sách mới, sao chép riêng từng cặp `[tên, giá]`.
- **B2.** Đặt vị trí đầu phần chưa xếp là `i`.
- **B3.** Giả sử phần tử tại `i` là nhỏ nhất; lần lượt so sánh với các phần tử phía sau theo giá rồi theo tên.
- **B4.** Ghi nhận vị trí phần tử nhỏ nhất.
- **B5.** Đổi phần tử nhỏ nhất với phần tử tại `i` (nếu khác vị trí).
- **B6.** Tăng `i` và lặp lại đến hết danh sách; trả về bản sao.

### Chạy tay trên năm mặt hàng

Ký hiệu `Tên(giá)`; các giá dưới đây tính bằng nghìn đồng/kg. Trước khi chạy:

`[Cải ngọt(18), Cà chua(25), Hành lá(8), Khoai tây(32), Cà rốt(22)]`

| Lượt | Phần tử nhỏ nhất ở phần chưa xếp | Danh sách sau lượt |
|---|---|---|
| 1 | Hành lá(8) | `[Hành lá(8), Cà chua(25), Cải ngọt(18), Khoai tây(32), Cà rốt(22)]` |
| 2 | Cải ngọt(18) | `[Hành lá(8), Cải ngọt(18), Cà chua(25), Khoai tây(32), Cà rốt(22)]` |
| 3 | Cà rốt(22) | `[Hành lá(8), Cải ngọt(18), Cà rốt(22), Khoai tây(32), Cà chua(25)]` |
| 4 | Cà chua(25) | `[Hành lá(8), Cải ngọt(18), Cà rốt(22), Cà chua(25), Khoai tây(32)]` |

### Lưu đồ Selection Sort

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép từng cặp vào danh sách mới]
    B --> C[i = 0]
    C --> D{i < n - 1?}
    D -- Không --> H[Trả về danh sách mới]
    D -- Có --> E[Tìm vị trí nhỏ nhất từ i đến n - 1]
    E --> F[Đổi phần tử nhỏ nhất với phần tử tại i]
    F --> G[i = i + 1]
    G --> D
    H --> I([Kết thúc])
```

## 5. Số phép so sánh

Với n mặt hàng, số lần so sánh khóa là:

`(n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2`.

Vì vậy thời gian chạy là `O(n²)`. Với 2.000 mặt hàng có `2.000 × 1.999 / 2 = 1.999.000` lần so sánh khóa. Số lần so sánh này gần như không đổi dù dữ liệu ban đầu đã được xếp hoặc chỉ gần xếp: ở mỗi lượt, Selection Sort vẫn phải quét toàn bộ phần chưa xếp để chắc chắn tìm được phần tử nhỏ nhất. Dữ liệu đã xếp có thể giảm số lần đổi chỗ, nhưng không giảm số lần quét/so sánh.

## 6. Vì sao sao chép từng cặp?

Nếu chỉ tạo bản sao nông như `items[:]`, danh sách mới và danh sách gốc vẫn cùng tham chiếu đến từng cặp con `[tên, giá]`. Khi đổi giá trong một cặp từ một danh sách, giá ở danh sách kia cũng đổi theo. Tạo mới từng cặp bằng cách sao chép `[name, price]` giúp hai danh sách độc lập: việc sắp xếp hoặc cập nhật phần tử trong kết quả không làm thay đổi dữ liệu gốc.
