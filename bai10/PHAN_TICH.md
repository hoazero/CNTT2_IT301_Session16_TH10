# PHÂN TÍCH VÀ THIẾT KẾ: BÁO CÁO BÁN CHẠY FPT SHOP

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem báo cáo | Danh sách các dòng bán `(mã_máy, số_lượng)` kiểu list, mỗi dòng là tuple | In danh sách mẫu máy theo số lượng giảm dần, nếu bằng nhau thì mã máy tăng dần. Ví dụ: `1. IP15-128: 3 máy` | Mã máy trống: `Bỏ qua dòng k: mã máy trống`. Số lượng không hợp lệ: `Bỏ qua dòng k: số lượng 'x' không hợp lệ`. Không có dữ liệu hợp lệ: `Chưa có dòng bán`. |
| 2. Thêm dòng bán | Mã mẫu máy kiểu chuỗi và số lượng kiểu chuỗi hoặc số | Thêm một tuple vào cuối danh sách và thông báo `Đã thêm dòng k` | Mã trống hoặc số lượng sai vẫn được thêm vào danh sách, sau đó sẽ bị bỏ qua khi lập báo cáo. |
| 3. Đo hiệu năng | Các kích thước dữ liệu n = 500, 1000, 2000 | In thời gian chạy của `slow_report` và `sales_report` theo mili giây | Không làm thay đổi dữ liệu gốc; không để lỗi đo thời gian làm dừng chương trình. |
| 4. Thoát | Lựa chọn `4` | Kết thúc chương trình | Lựa chọn ngoài phạm vi hoặc không hợp lệ phải thông báo và cho phép nhập lại. |

**Các quy tắc xử lý dữ liệu:**

- Mã mẫu máy được loại bỏ khoảng trắng ở hai đầu bằng `strip()`.
- Mã được chuyển thành chữ in hoa bằng `upper()` để thống nhất cách viết.
- Mã trống bị bỏ qua.
- Số lượng phải là số nguyên dương.
- Các giá trị `0`, `-1`, `x`, `2.5` đều không hợp lệ.
- Số thứ tự dòng bắt đầu từ 1, kể cả những dòng bị bỏ qua.
- Các dòng lỗi phải được thông báo theo thứ tự xuất hiện trong danh sách.
- Khi tổng số lượng bằng nhau, mã mẫu máy được sắp xếp theo thứ tự chữ cái tăng dần.

## 2. Luồng chương trình

### 2.1. Khởi tạo

1. Gọi `make_sales()` để tạo dữ liệu bán hàng mẫu.
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Thực hiện chức năng tương ứng.

### 2.2. Xem báo cáo bán chạy

1. Gọi `sales_report()` với danh sách dữ liệu bán hàng.
2. Duyệt từng dòng bán.
3. Kiểm tra và chuẩn hóa mã mẫu máy.
4. Kiểm tra số lượng có phải số nguyên dương hay không.
5. Nếu dữ liệu hợp lệ, cộng số lượng vào từ điển tổng hợp.
6. Nếu dữ liệu không hợp lệ, ghi nhận thông báo lỗi và số thứ tự dòng.
7. Sắp xếp các mẫu máy theo số lượng giảm dần và mã máy tăng dần.
8. Trả về báo cáo và danh sách lỗi để chương trình menu in kết quả.

### 2.3. Thêm dòng bán

1. Nhập mã mẫu máy.
2. Nhập số lượng.
3. Gọi `add_sale()` để thêm dữ liệu vào cuối danh sách.
4. Thông báo số thứ tự dòng vừa thêm.
5. Không cần kiểm tra tính hợp lệ ngay khi thêm; việc kiểm tra được thực hiện khi lập báo cáo.

### 2.4. Đo hiệu năng

1. Tạo dữ liệu với các kích thước 500, 1000 và 2000 dòng.
2. Sử dụng cùng một bộ dữ liệu cho hai thuật toán.
3. Đo thời gian thực hiện `slow_report()`.
4. Đo thời gian thực hiện `sales_report()`.
5. Chuyển kết quả sang mili giây.
6. In bảng so sánh thời gian chạy.

### 2.5. Thoát chương trình

Khi người dùng chọn 4, kết thúc vòng lặp và chương trình.

## 3. Vì sao slow_report chậm

`slow_report()` là phiên bản thuật toán ban đầu, ưu tiên tính đúng đắn nhưng chưa tối ưu hiệu năng.

Gọi:

- `n`: Tổng số dòng bán hàng.
- `U`: Tổng số máy bán hợp lệ sau khi xử lý.
- `m`: Số mẫu máy khác nhau, với `m <= n`.

Nếu phiên bản cũ sử dụng danh sách `units` để lưu từng máy bán ra, sau đó tìm kiếm và đếm số lần xuất hiện của từng mẫu máy, độ phức tạp có thể là:

- Duyệt dữ liệu: O(n).
- Tìm kiếm và đếm bằng cách duyệt lại danh sách: O(m × U).
- Sắp xếp kết quả: phụ thuộc vào thuật toán sắp xếp được sử dụng.

Trong trường hợp xấu nhất, khi có nhiều mẫu máy khác nhau, chi phí tìm kiếm và đếm có thể tăng rất lớn.

**Phần chậm nhất:** Việc tìm kiếm và đếm số lượng của từng mẫu máy bằng cách duyệt lại danh sách nhiều lần.

**Bộ nhớ phụ của danh sách `units`:**

Mỗi máy bán hợp lệ được lưu thành một phần tử, vì vậy danh sách cần O(U) bộ nhớ phụ. Nếu mỗi dòng hợp lệ tương ứng một máy, U có thể gần bằng n.

## 4. Thiết kế sales_report và vì sao cùng kết quả

### 4.1. Cấu trúc dữ liệu sử dụng

Sử dụng từ điển `dict` để lưu tổng số lượng theo từng mã mẫu máy.

Ví dụ:

```python
{
    "IP15-128": 3,
    "OPPO-A3": 3,
    "SS-A55": 3,
    "RN13": 1
}
```

Mỗi khóa là một mã mẫu máy đã chuẩn hóa, mỗi giá trị là tổng số lượng máy bán được.

### 4.2. Các bước thực hiện

1. Tạo từ điển rỗng để lưu tổng số lượng.
2. Duyệt danh sách dòng bán đúng một lần.
3. Chuẩn hóa mã máy bằng `strip()` và `upper()`.
4. Kiểm tra mã máy có bị trống hay không.
5. Kiểm tra số lượng là số nguyên dương.
6. Nếu hợp lệ, cộng số lượng vào từ điển.
7. Nếu không hợp lệ, lưu thông báo lỗi cùng số thứ tự dòng.
8. Chuyển các cặp mã máy và tổng số lượng thành danh sách kết quả.
9. Sắp xếp theo hai tiêu chí:
   - Tổng số lượng giảm dần.
   - Mã máy tăng dần.
10. Trả về báo cáo và danh sách dòng bị bỏ qua.

### 4.3. Độ phức tạp

| Công đoạn | Độ phức tạp |
|---|---|
| Duyệt và kiểm tra n dòng | O(n) |
| Chuẩn hóa mã và cập nhật dict | O(n) trung bình |
| Chuyển dữ liệu thành danh sách | O(m) |
| Sắp xếp bằng Insertion Sort | O(m²) trường hợp xấu nhất |
| Tổng thể | O(n + m²) |

Bộ nhớ phụ:

- Từ điển lưu m mẫu máy: O(m).
- Danh sách kết quả: O(m).
- Danh sách thông báo lỗi: O(n) trong trường hợp tất cả dòng đều không hợp lệ.

### 4.4. Vì sao kết quả giống slow_report

Hai thuật toán sử dụng cùng quy tắc nghiệp vụ:

- Cùng chuẩn hóa mã máy.
- Cùng điều kiện xác định dòng hợp lệ.
- Cùng cách cộng số lượng.
- Cùng thứ tự ưu tiên khi sắp xếp.
- Cùng cách đánh số dòng và ghi nhận lỗi.

Vì vậy, với mọi dữ liệu đầu vào, nếu triển khai đúng các quy tắc của `slow_report`, kết quả báo cáo và danh sách lỗi của `sales_report` sẽ giống hoàn toàn.

Thuật toán mới không sửa đổi danh sách dữ liệu gốc và không cần gọi lại `slow_report()`.

## 5. Bảng số đo trên máy của bạn

| n | Bản cũ (ms) | Bản mới (ms) |
|---:|---:|---:|
| 500 | ... | ... |
| 1000 | ... | ... |
| 2000 | ... | ... |

**Phiên bản Python:** ... 

**Máy đo:** ...

**Nhận xét:**

Qua bảng đo, có thể so sánh thời gian thực hiện của hai thuật toán trên cùng bộ dữ liệu.

Bản mới sử dụng từ điển để tổng hợp số lượng, hạn chế việc tìm kiếm và đếm lặp lại. Vì vậy, khi số lượng dòng bán tăng lên, thuật toán mới có khả năng tiết kiệm thời gian đáng kể so với bản cũ.

## 6. Nghiên cứu mở rộng: collections.Counter

### 6.1. Giới thiệu

`collections.Counter` là một lớp có sẵn trong Python, thuộc module `collections`, dùng để đếm số lần xuất hiện của các phần tử trong một tập dữ liệu.

Counter hoạt động tương tự một từ điển, trong đó:

- Key là phần tử cần đếm.
- Value là số lần xuất hiện của phần tử đó.

Ví dụ:

```python
from collections import Counter

models = ["IP15-128", "OPPO-A3", "IP15-128", "SS-A55"]

counter = Counter(models)

print(counter)
```

Kết quả:

```python
Counter({
    'IP15-128': 2,
    'OPPO-A3': 1,
    'SS-A55': 1
})
```

### 6.2. Phương thức most_common()

`most_common()` trả về các phần tử theo số lần xuất hiện giảm dần.

Ví dụ:

```python
counter.most_common()
```

Kết quả:

```python
[
    ("IP15-128", 2),
    ("OPPO-A3", 1),
    ("SS-A55", 1)
]
```

### 6.3. most_common() có đảm bảo mã tăng dần khi bằng số lượng không?

Không nên sử dụng trực tiếp `most_common()` nếu yêu cầu kết quả bắt buộc là khi hai mẫu máy có cùng số lượng thì mã máy phải tăng dần.

Theo tài liệu Python, các phần tử có số lượng bằng nhau trong `most_common()` được sắp xếp theo thứ tự gặp chúng lần đầu trong dữ liệu.

Do đó, thứ tự này phụ thuộc vào thứ tự đầu vào, không nhất thiết trùng với thứ tự chữ cái.

Có thể khắc phục bằng cách sắp xếp kết quả theo khóa:

```python
result = sorted(
    counter.items(),
    key=lambda item: (-item[1], item[0])
)
```

Cách này đảm bảo:

1. Số lượng giảm dần.
2. Mã mẫu máy tăng dần nếu số lượng bằng nhau.

### 6.4. So sánh Counter với dict

| Tiêu chí | dict | Counter |
|---|---|---|
| Mục đích | Lưu trữ cặp khóa - giá trị | Đếm số lần xuất hiện |
| Cộng số lượng | Phải tự cập nhật | Có thể sử dụng phép cập nhật |
| most_common() | Không có | Có |
| Sắp xếp theo hai tiêu chí | Phải tự thực hiện | Vẫn cần sắp xếp thêm |
| Khả năng áp dụng | Linh hoạt | Phù hợp bài toán đếm |

### 6.5. Kết luận

`Counter` là một công cụ hữu ích để tổng hợp số lượng mẫu máy bán ra. Tuy nhiên, `most_common()` không tự đảm bảo thứ tự mã máy tăng dần khi số lượng bằng nhau.

Để đáp ứng chính xác yêu cầu nghiệp vụ của FPT Shop, cần kết hợp Counter với bước sắp xếp theo hai tiêu chí.

Trong bài tập này, cả `dict` và `Counter` đều có thể giải quyết hiệu quả việc tổng hợp dữ liệu. Việc lựa chọn phụ thuộc vào mục đích sử dụng và yêu cầu kiểm soát thuật toán.

**Nguồn đã đọc:**

- Python Documentation – collections.Counter: https://docs.python.org/3/library/collections.html#collections.Counter
- Python Documentation – Sorting Techniques: https://docs.python.org/3/howto/sorting.html
