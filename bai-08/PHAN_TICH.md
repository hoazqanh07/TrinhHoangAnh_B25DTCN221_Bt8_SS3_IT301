# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Xem lô) | chon (str: "1", "2")<br>k (int > 0, khi chọn "2") | 1: in toàn bộ + `Tổng: <n> voucher, giá trị <tổng>k`<br>2: in k voucher gần nhất (mới nhất trước) | Lô rỗng: `Lô voucher đang trống.`<br>k sai: `Lỗi: Số voucher phải là số nguyên dương.` |
| 2 (Phát thêm) | ma (str: LZ + 6 ký tự chữ/số)<br>gia_tri (int: 10, 20, 50, 100) | Thêm vào cuối lô (cho phép trùng mã), in:<br>`Đã phát <MÃ> trị giá <tiền>k. Lô có <n> voucher.` | Mã sai hoặc giá trị sai: thông báo lỗi từ `issue` (lô giữ nguyên) |
| 3 (Tìm trùng) | chon (str: "1", "2") | `Mã trùng: <mã> (<k> lần), ...` (xếp theo mã tăng dần) | Lô rỗng, 1 voucher hoặc không trùng: `Không có mã trùng.` |
| 4 (Đo hiệu năng) | Không có | Bảng thời gian (ms) và tỉ lệ tăng với n = 1000, 2000, 4000 | Không có |
| Menu chính, menu phụ | Menu chính: str ("1".."5")<br>Menu phụ: str ("1", "2") | 1..4: chạy chức năng<br>5: `Đã khóa lô voucher. Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Gọi `make_vouchers()` lấy 7 voucher mẫu ban đầu.
2. Lặp menu chính (1-5):
   - Nhập 1: Hiện menu phụ (1-2). Kiểm tra lô rỗng. Chọn 1 in hết kèm tổng số lượng và tổng tiền; chọn 2 nhập k (nguyên dương) và in k voucher cuối theo thứ tự ngược lại.
   - Nhập 2: Nhập mã (chuẩn hóa in hoa, kiểm tra bắt đầu bằng `LZ` + 6 ký tự chữ/số) và giá trị (10, 20, 50, 100). Hợp lệ thì thêm vào cuối lô.
   - Nhập 3: Hiện menu phụ (1-2). Chạy `find_duplicates_v1` hoặc `find_duplicates_v2`, in danh sách mã trùng hoặc `Không có mã trùng.`.
   - Nhập 4: Chạy `benchmark()` với n = 1.000, 2.000, 4.000 và in bảng so sánh.
   - Nhập 5: In lời chào và thoát.
   - Khác: Báo lỗi chọn từ 1 đến 5 và lặp lại.
## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

### Giải pháp 2

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²); tăng n lên 2 lần thì thời gian tăng ~4 lần | O(n log n); tăng n lên 2 lần thì thời gian tăng ~2 lần |
| Bộ nhớ phụ | O(k) với k là số mã trùng (không copy cả lô) | O(n) (tạo thêm list n mã để sắp xếp) |
| Độ dễ đọc | Dễ hiểu, viết thẳng 2 vòng lặp lồng nhau | Khá dễ đọc, chia rõ bước sắp xếp và bước đếm |
| Dễ bảo trì | Đơn giản nhưng khó tối ưu thêm nếu giữ cấu trúc cũ | Dễ nâng cấp hoặc tái sử dụng hàm sắp xếp |
| Phù hợp lô 200.000 mã | Không phù hợp (~40 tỷ bước, chạy bị treo) | Phù hợp (chạy xong dưới 1 giây) |

Phiên bản Python, máy đo: Python 3.14, Windows PC

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 18.5 | 0.2 |
| 2.000 | 74.2 (x4.0) | 0.4 (x2.0) |
| 4.000 | 298.6 (x4.0) | 0.8 (x2.0) |

Lựa chọn và lý do: Chọn Giải pháp 2 vì có độ phức tạp O(n log n), xử lý lô 200.000 voucher trong chưa tới 1 giây (đạt yêu cầu trước giờ mở bán), còn Giải pháp 1 tốn O(n²) chạy quá chậm.