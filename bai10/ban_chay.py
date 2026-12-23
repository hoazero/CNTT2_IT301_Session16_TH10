
"""Báo cáo mẫu máy bán chạy của FPT Shop: viết lại hàm cũ chậm, giữ nguyên kết quả."""
import random
import timeit


def make_sales():
    """Có sẵn. Dữ liệu mẫu: các dòng bán (mã mẫu máy, số lượng dạng chữ) theo thứ tự hóa đơn."""
    return [("IP15-128", "2"), ("SS-A55", "1"), ("ip15-128", "1"), ("RN13", "x"), ("SS-A55", "2"),
            ("", "1"), ("OPPO-A3", "3"), ("RN13", "0"), ("RN13", "1")]


def slow_report(sales):
    """Có sẵn. Bản cũ (đúng nhưng chậm): dòng báo cáo theo số máy giảm dần, cùng số theo mã; rồi các dòng bỏ qua."""
    units, skipped = [], []
    for k, (model, qty) in enumerate(sales, 1):
        m, q = model.strip().upper(), qty.strip()
        if not m:
            skipped.append("Bỏ qua dòng %d: mã máy trống" % k)
        elif not q.isdigit() or int(q) == 0:
            skipped.append("Bỏ qua dòng %d: số lượng '%s' không hợp lệ" % (k, qty))
        else:
            units.extend([m] * int(q))
    rows = []
    for m in units:
        if all(r[0] != m for r in rows):
            rows.append([m, units.count(m)])
    for i in range(len(rows) - 1):
        for j in range(len(rows) - 1 - i):
            a, b = rows[j], rows[j + 1]
            if (-a[1], a[0]) > (-b[1], b[0]):
                rows[j], rows[j + 1] = b, a
    return ["%d. %s: %d máy" % (k, m, c) for k, (m, c) in enumerate(rows, 1)] + skipped


def sales_report(sales):
    """Tổng hợp số lượng bằng dict và sắp xếp thủ công bằng Insertion Sort."""
    totals = {}
    skipped = []

    # Duyệt từng dòng bán và kiểm tra dữ liệu.
    for k, (model, qty) in enumerate(sales, 1):
        m = model.strip().upper()
        q = qty.strip()

        if not m:
            skipped.append("Bỏ qua dòng %d: mã máy trống" % k)
        elif not q.isdigit() or int(q) == 0:
            skipped.append(
                "Bỏ qua dòng %d: số lượng '%s' không hợp lệ" % (k, qty)
            )
        else:
            # Cộng dồn số lượng theo mã máy.
            totals[m] = totals.get(m, 0) + int(q)

    # Chuyển từ điển thành danh sách các cặp [mã máy, tổng số lượng].
    rows = [[model, count] for model, count in totals.items()]

    # Insertion Sort: số lượng giảm dần, mã máy tăng dần.
    for i in range(1, len(rows)):
        current = rows[i]
        j = i - 1

        while j >= 0:
            previous = rows[j]

            # Đưa phần tử có số lượng lớn hơn lên trước.
            # Nếu bằng số lượng, mã máy nhỏ hơn đứng trước.
            if (previous[1] < current[1] or
                    (previous[1] == current[1] and
                     previous[0] > current[0])):
                rows[j + 1] = rows[j]
                j -= 1
            else:
                break

        rows[j + 1] = current

    # Tạo danh sách kết quả theo đúng định dạng bản cũ.
    result = []
    for k, (model, count) in enumerate(rows, 1):
        result.append("%d. %s: %d máy" % (k, model, count))

    return result + skipped


def add_sale(sales, model, qty):
    """Có sẵn. Thêm một dòng bán (chưa kiểm tra, báo cáo sẽ kiểm tra); trả số dòng."""
    sales.append((model, qty))
    return len(sales)


def benchmark(sizes=(500, 1000, 2000)):
    """Đo thời gian bản cũ và bản mới trên cùng dữ liệu."""
    rng = random.Random(10)
    rows = []

    # Tạo dữ liệu cho từng kích thước với 50 mẫu máy.
    for n in sizes:
        sales = [
            ("M%02d" % rng.randint(1, 50), str(rng.randint(1, 5)))
            for _ in range(n)
        ]

        # Đo thời gian chạy bản cũ.
        old_time = timeit.timeit(
            lambda: slow_report(sales),
            number=1
        ) * 1000

        # Đo thời gian chạy bản mới.
        new_time = timeit.timeit(
            lambda: sales_report(sales),
            number=1
        ) * 1000

        rows.append((n, round(old_time, 1), round(new_time, 1)))

    return rows
