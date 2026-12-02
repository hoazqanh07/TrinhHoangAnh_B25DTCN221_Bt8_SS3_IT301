"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    clean_code = code_text.strip().upper()
    if (
        len(clean_code) != 8
        or not clean_code.startswith("LZ")
        or not clean_code.isalnum()
        or not clean_code.isascii()
    ):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    raw_val = value_text.strip()
    if not raw_val.isdigit() or int(raw_val) not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    new_voucher = [clean_code, int(raw_val)]
    vouchers.append(new_voucher)
    return new_voucher


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    total = 0
    for voucher in vouchers:
        total += voucher[1]
    return total


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    n = len(vouchers)
    duplicates = []

    for i in range(n):
        current_code = vouchers[i][0]
        # Kiểm tra mã này đã được xử lý ở vị trí trước đó chưa
        already_checked = False
        for prev in range(i):
            if vouchers[prev][0] == current_code:
                already_checked = True
                break
        if already_checked:
            continue

        # Đếm tổng số lần xuất hiện từ vị trí i tới cuối
        count = 1
        for j in range(i + 1, n):
            if vouchers[j][0] == current_code:
                count += 1

        if count >= 2:
            duplicates.append((current_code, count))

    return sorted(duplicates, key=lambda item: item[0])


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    n = len(vouchers)
    if n < 2:
        return []

    # Tạo bản sao các mã và sắp xếp tăng dần để đưa các mã trùng về cạnh nhau
    sorted_codes = sorted(voucher[0] for voucher in vouchers)
    duplicates = []

    i = 0
    while i < n:
        j = i + 1
        while j < n and sorted_codes[j] == sorted_codes[i]:
            j += 1
        count = j - i
        if count >= 2:
            duplicates.append((sorted_codes[i], count))
        i = j

    return duplicates


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for n in sizes:
        vouchers = make_big_vouchers(n)
        t_v1 = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number)
        t_v2 = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number)
        ms_v1 = (t_v1 / number) * 1000
        ms_v2 = (t_v2 / number) * 1000
        results.append((n, ms_v1, ms_v2))
    return results