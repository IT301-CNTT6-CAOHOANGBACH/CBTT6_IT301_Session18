# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Dữ liệu và quy tắc chung

Mỗi sản phẩm là một danh sách `[mã, tên, giá]`; giá tính bằng nghìn đồng. Khóa sắp xếp gồm giá tăng dần, sau đó mã tăng dần (không phân biệt chữ hoa/thường). Một phép so sánh là một lần so sánh **hai sản phẩm theo cả khóa này**; so cả giá và mã vẫn chỉ tính là một phép so sánh.

## 2. Input / Output và trường hợp dữ liệu

| Chức năng | Input | Output khi thành công |
|---|---|---|
| Xem theo giá | Chọn một trong ba thuật toán: Selection, Bubble hoặc Insertion | Danh sách đã xếp và số phép so sánh |
| Thêm sản phẩm | Mã, tên, giá nhập dưới dạng chuỗi | Thông báo mã đã thêm; danh sách được nối thêm một sản phẩm |
| Đo thời gian | Các kích thước 500, 1.000, 2.000 | Bảng thời gian từng thuật toán, đơn vị mili giây |
| Thoát | Chọn `4` ở menu chính | `Tạm biệt!` |

**Dữ liệu hợp lệ:** mã `DMX` và đúng 3 chữ số (chẳng hạn `dmx115`), mã chưa tồn tại, tên có ký tự khác khoảng trắng, giá là số nguyên từ 10 đến 100000.

**Dữ liệu không hợp lệ:** mã sai tiền tố/độ dài, mã trùng (không phân biệt hoa thường), tên rỗng hoặc toàn khoảng trắng, giá không phải số nguyên, giá ngoài khoảng cho phép, hoặc chuỗi giá rỗng. Chương trình in chính xác thông báo:

- `Lỗi: Mã phải có dạng DMX và 3 chữ số`
- `Lỗi: Mã đã có: <mã>`
- `Lỗi: Tên sản phẩm không được để trống`
- `Lỗi: Giá phải là số nguyên từ 10 đến 100000`

Mã được chuẩn hóa thành chữ hoa, tên được bỏ khoảng trắng ở hai đầu. Kiểm tra hoàn tất trước khi nối sản phẩm vào danh sách; vì vậy dữ liệu không hợp lệ không làm thay đổi danh sách gốc. Lựa chọn menu phụ không hợp lệ in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`; menu chính dùng khoảng `1 đến 4`.

## 3. Luồng hoạt động

```text
Khởi tạo danh sách mẫu
Lặp:
    In menu chính, đọc lựa chọn
    Nếu 1: đọc lựa chọn thuật toán
        Nếu hợp lệ: sắp xếp bản sao, in từng sản phẩm và số so sánh
        Nếu sai: in thông báo menu phụ
    Nếu 2: đọc mã, tên, giá
        Kiểm tra toàn bộ dữ liệu; hợp lệ thì thêm, sai thì in lỗi
    Nếu 3: tạo dữ liệu và đo từng thuật toán, in bảng mili giây
    Nếu 4: in lời chào tạm biệt và kết thúc
    Còn lại: in thông báo menu chính không hợp lệ
```

## 4. Nguyên lý và lưu đồ ba thuật toán

### Selection Sort

Ở mỗi vị trí chưa xếp, duyệt phần còn lại để tìm sản phẩm nhỏ nhất theo khóa giá/mã, sau đó đổi chỗ với vị trí hiện tại. Số lần so sánh luôn là `n(n-1)/2`, kể cả khi danh sách đã có thứ tự.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[i = 0]
    B --> C{i < n - 1?}
    C -- Không --> Z([Kết thúc])
    C -- Có --> D[min = i; j = i + 1]
    D --> E{j < n?}
    E -- Có --> F[Đếm 1 và so sản phẩm j với min]
    F --> G{j nhỏ hơn min?}
    G -- Có --> H[min = j]
    G -- Không --> I[j = j + 1]
    H --> I
    I --> E
    E -- Không --> J[Đổi rows i và min nếu khác nhau]
    J --> K[i = i + 1]
    K --> C
```

### Bubble Sort có cờ dừng sớm

So sánh các cặp liền kề và đổi chỗ nếu sai thứ tự. Mỗi lượt không có hoán đổi nghĩa là danh sách đã xếp xong, nên dừng sớm. Các lần so sánh cuối của lượt vẫn được tính.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Đặt end = n - 1]
    B --> C{end > 0?}
    C -- Không --> Z([Kết thúc])
    C -- Có --> D[swapped = false; j = 0]
    D --> E{j < end?}
    E -- Có --> F[Đếm 1 và so cặp j, j + 1]
    F --> G{Cặp sai thứ tự?}
    G -- Có --> H[Đổi chỗ; swapped = true]
    G -- Không --> I[j = j + 1]
    H --> I
    I --> E
    E -- Không --> J{swapped?}
    J -- Không --> Z
    J -- Có --> K[end = end - 1]
    K --> C
```

### Insertion Sort

Xem phần bên trái là đã xếp. Lấy từng sản phẩm tiếp theo, so sánh với các sản phẩm đứng trước và dịch những sản phẩm lớn hơn sang phải để chèn vào vị trí phù hợp. Mỗi lần so hai sản phẩm được tính một phép; lần so khiến vòng lặp dừng cũng được tính.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[i = 1]
    B --> C{i < n?}
    C -- Không --> Z([Kết thúc])
    C -- Có --> D[Lấy current = rows i; đặt j = i]
    D --> E{j > 0?}
    E -- Không --> H[Chèn current tại j]
    E -- Có --> F[Đếm 1; so current với rows j - 1]
    F --> G{current nhỏ hơn?}
    G -- Không --> H
    G -- Có --> I[Dịch rows j - 1 sang phải; j = j - 1]
    I --> E
    H --> J[i = i + 1]
    J --> C
```

## 5. Chạy tay trên năm sản phẩm mẫu

Ký hiệu dưới đây là `mã:giá`:

```text
Ban đầu: 104:1290, 101:690, 107:890, 102:690, 110:2190
```

**Selection Sort**

| Lượt | So sánh trong phần chưa xếp | Kết quả sau lượt |
|---|---|---|
| 1 | 4; nhỏ nhất là `101:690` | `101, 104, 107, 102, 110` |
| 2 | 3; nhỏ nhất là `102:690` | `101, 102, 107, 104, 110` |
| 3 | 2; nhỏ nhất là `107:890` | `101, 102, 107, 104, 110` |
| 4 | 1 | `101, 102, 107, 104, 110` |

Tổng `4 + 3 + 2 + 1 = 10` phép so sánh.

**Bubble Sort**

| Lượt | Số so sánh | Kết quả sau lượt |
|---|---:|---|
| 1 | 4 | `101, 107, 102, 104, 110` |
| 2 | 3 | `101, 102, 107, 104, 110` |
| 3 | 2 | `101, 102, 107, 104, 110` |

Lượt cuối không đổi chỗ nên dừng; tổng `4 + 3 + 2 = 9` phép so sánh.

**Insertion Sort**

| Sản phẩm được chèn | So sánh trong lượt | Danh sách sau lượt |
|---|---:|---|
| `101:690` | 1 | `101, 104, 107, 102, 110` |
| `107:890` | 2 | `101, 107, 104, 102, 110` |
| `102:690` | 3 | `101, 102, 107, 104, 110` |
| `110:2190` | 1 | `101, 102, 107, 104, 110` |

Tổng `1 + 2 + 3 + 1 = 7` phép so sánh.

Kết quả chung: `DMX101`, `DMX102`, `DMX107`, `DMX104`, `DMX110`; trong đó hai sản phẩm giá 690 được xếp theo mã. Khi so sánh sản phẩm có cùng giá, cả giá và mã tạo thành **một khóa**; do đó chỉ tính một phép so sánh hai sản phẩm, không tính riêng giá và mã.

## 6. Số phép so sánh với 100 sản phẩm

| Trạng thái đầu vào | Selection | Bubble có dừng sớm | Insertion |
|---|---:|---:|---:|
| Đã xếp tăng dần | 4950 | 99 | 99 |
| Xếp ngược | 4950 | 4950 | 4950 |

Selection luôn so sánh tất cả cặp giữa phần chưa xếp: `99 + 98 + ... + 1 = 4950`. Bubble trên đầu vào đã xếp cần một lượt `99` cặp rồi dừng; trên đầu vào ngược cần `99 + 98 + ... + 1 = 4950`. Insertion trên đầu vào đã xếp chỉ cần một lần so sánh để kết thúc mỗi lượt chèn (`99`); trên đầu vào ngược, mỗi sản phẩm phải được so với toàn bộ phần đã xếp trước nó, tổng `4950`.

## 7. Đo thời gian thực tế

Đo bằng `timeit` một lần cho mỗi tổ hợp kích thước/thuật toán. Mỗi bộ dữ liệu được tạo trước khi tính giờ bằng một đối tượng `random.Random(5)`; ba thuật toán dùng cùng bộ dữ liệu và tự tạo bản sao bên trong hàm sắp xếp. Phần đo chỉ gọi thuật toán, không tạo dữ liệu và không in kết quả.

Môi trường đo: **Python 3.12.3** (`MSC v.1938 64 bit (AMD64)`), Windows 10.

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---:|---:|---:|---:|
| 500 | 48.02 | 57.14 | 26.45 |
| 1.000 | 223.69 | 283.56 | 149.17 |
| 2.000 | 838.44 | 1136.48 | 603.20 |

Khi tăng n gấp đôi, tỷ lệ thời gian đo được là:

| Thuật toán | 500 → 1.000 | 1.000 → 2.000 |
|---|---:|---:|
| Selection | 4.66 lần | 3.75 lần |
| Bubble | 4.96 lần | 4.01 lần |
| Insertion | 5.64 lần | 4.04 lần |

Các thuật toán này có thời gian trung bình/bình phương gần `O(n²)`, nên khi n gấp đôi, số thao tác chính thường tăng gần bốn lần. Số đo có thể lệch do nhiễu hệ thống, bộ nhớ đệm, tiến trình nền và chỉ đo một lần; số đo insertion ở cỡ nhỏ đặc biệt dễ dao động tương đối.

## 8. Độ phức tạp và ý nghĩa số đo

Selection Sort có `O(n²)` phép so sánh ở mọi trường hợp. Bubble Sort có trường hợp tốt `O(n)` nhờ cờ dừng sớm, nhưng trung bình và xấu là `O(n²)`. Insertion Sort tốt nhất `O(n)` khi dữ liệu đã xếp, còn trung bình và xấu là `O(n²)`.

Số phép so sánh là thước đo thuật toán ổn định và có thể lặp lại trên các máy khác nhau; thời gian thực tế còn phụ thuộc phần cứng, hệ điều hành, phiên bản Python và tải nền. Độ phức tạp lý thuyết mô tả xu hướng tăng của số thao tác khi n lớn, không phải một con số mili giây cố định. Thời gian đo là kết quả thực nghiệm của một môi trường và một lần chạy, không thay thế phân tích lý thuyết.
