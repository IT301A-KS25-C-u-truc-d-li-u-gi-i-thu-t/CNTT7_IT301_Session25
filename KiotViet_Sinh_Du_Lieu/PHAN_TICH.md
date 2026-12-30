# PHÂN TÍCH – KIOTVIET: SINH DỮ LIỆU KIỂM THỬ

## 1. Khoảng giá không hợp lệ
`high = rng.randint(0, 9)` sinh high độc lập với low, nên có thể high < low. Sửa thành `rng.randint(low, 9)`.

Với ([3, 5], 7, 2), count_brute trả 0 vì không có giá thỏa 7 <= price <= 2. count_fast trả 0 - 2 = -2. Bộ này vi phạm điều kiện đầu vào nên không chứng minh được lỗi của hàm trên dữ liệu hợp lệ.

## 2. Danh sách giá chưa xếp và miền giá quá rộng
`prices = [rng.randint(0, 1000000) for _ in range(size)]` sinh giá quá lớn và không sắp xếp. Bisect dùng tìm kiếm nhị phân, cần danh sách tăng dần để xác định đúng vị trí chèn. Sửa miền thành 0..9 rồi gọi prices.sort().

## 3. Điều kiện làm lộ lỗi thật
Với dữ liệu hợp lệ, bisect_left(high) loại tất cả giá bằng high, trong khi khoảng [low, high] phải bao gồm cả high. Hai hàm khác nhau khi có ít nhất một giá bằng high.

Với n giá độc lập, xác suất có ít nhất một giá bằng high là 1 - (1 - 1/M)^n, trong đó M là số giá trị có thể sinh. Vì size phân bố đều từ 0 đến 8, xác suất trung bình là tổng xác suất theo từng n chia 9.
- M = 1.000.001: xấp xỉ 0,0004% mỗi bộ (4 phần triệu).
- M = 10: xấp xỉ 31,94% mỗi bộ.

Ước lượng này xét việc trùng high, không giả định dữ liệu legacy đã hợp lệ. Thực tế sau sửa, seed 1 có 63/200 bộ trùng high (31,5%). Giữ nguyên count_fast theo đề để phát hiện lỗi.

## 4. Hai lỗi về hạt giống
- `size = random.randint(0, 8)` dùng bộ sinh toàn cục thay vì rng được truyền vào.
- `rng = random.Random()` không truyền seed.

Chỉ sửa một chỗ không đủ vì nguồn ngẫu nhiên còn lại vẫn không được kiểm soát bởi seed. Sửa cả hai thành `rng.randint(0, 8)` và `random.Random(seed)`.

## 5. Chạy tay ba bộ đầu seed 1

| Bộ | prices | low | high | count_brute | count_fast |
|---|---|---:|---:|---:|---:|
| 1 | [1, 9] | 4 | 4 | 0 | 1 - 1 = 0 |
| 2 | [0, 1, 3, 6, 7, 7, 7] | 6 | 9 | 4 | 7 - 3 = 4 |
| 3 | [] | 7 | 8 | 0 | 0 - 0 = 0 |

Không bộ nào trong ba bộ đầu làm lộ lỗi vì không có giá bằng high. Kết quả chạy thật cũng lần lượt là (0,0), (4,4), (0,0).

## 6. Thứ tự gọi randint
Bộ sinh giả ngẫu nhiên có trạng thái thay đổi sau mỗi lần lấy số. Phải sinh size, rồi size giá, sắp xếp, sinh low, cuối cùng sinh high. Nếu sinh low trước size, các số được dùng cho mục đích khác và có thể làm thay đổi số lượt gọi tiếp theo. Dữ liệu vẫn có thể tái lập nếu giữ seed và thứ tự mới, nhưng không còn khớp đặc tả và kết quả mẫu.

## 7. Bốn kiểm tra bắt buộc

| Kiểm tra | Mong đợi | Kết quả chạy thật |
|---|---|---|
| 500 bộ từ rng seed 5: độ dài 0..8, giá 0..9, đã xếp, 0 <= low <= high <= 9 | Tất cả hợp lệ | PASS |
| make_cases(7, 50) == make_cases(7, 50) | True | True – PASS |
| make_cases(7, 50) != make_cases(8, 50) | True | True – PASS |
| make_cases(1, 0) | [] | [] – PASS |

Các kiểm tra trên nằm trong bộ 6 test được cung cấp và đã chạy thành công bằng `python -m pytest -q`.

## 8. Kết quả console thực tế

```text
[([1, 9], 4, 4), ([0, 1, 3, 6, 7, 7, 7], 6, 9), ([], 7, 8)]
200 bộ: 26 rỗng, 108 có giá trùng, 63 có giá bằng high, 0 không hợp lệ
số bộ làm lộ lỗi: 63
chạy lại có ra đúng các bộ đó: True
```

Pytest: 6 passed.
