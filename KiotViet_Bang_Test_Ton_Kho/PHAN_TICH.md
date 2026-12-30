# PHÂN TÍCH VÀ THIẾT KẾ — KIOTVIET

## 1. Input / Output

| Hàm | Input | Output | Trường hợp biên |
|---|---|---|---|
| groups_of | ((stock, threshold), expected) | List tên nhóm theo GROUPS | Rỗng chỉ thuộc nhóm rỗng; một dòng có thể thuộc nhiều nhóm hoặc không nhóm nào. Trùng xét số tồn, thứ tự xét mã; không tồn tại yêu cầu stock không rỗng và expected rỗng. |
| missing_groups | List các case | List nhóm chưa xuất hiện | Bảng rỗng trả đủ GROUPS; đủ nhóm trả []. |
| first_kill | List case, hàm func | Số dòng lỗi đầu tiên (từ 1) hoặc None | Ngoại lệ được tính là lỗi; truyền bản sao stock để tránh thay đổi bảng; bảng rỗng trả None. |
| table_report | cases, reference, buggy | List chuỗi báo cáo | Expected sai: báo sai ở dòng đầu tiên; đủ nhóm ghi không; bản lỗi không bị bắt ghi LỌT. |

Năm bẫy: dùng các if độc lập để nhận nhiều nhóm; bắt Exception khi chạy hàm; stock.copy() bảo vệ list gốc (các phần tử là tuple chứa chuỗi và số nguyên); kiểm tra reference để phát hiện expected sai; kiểm tra từng bản lỗi riêng vì đủ nhóm không đồng nghĩa bắt đủ lỗi.

## 2. Phân tích bốn bản lỗi

| Bản | Dòng sai | Nguyên nhân / nhóm biên | Dữ liệu nhỏ nhất | Đúng | Sai |
|---|---|---|---|---|---|
| v1 | quantity <= threshold | Nhầm biên bằng ngưỡng; một phần tử, không tồn tại | [(A,5)], ngưỡng 5 | [] | [A] |
| v2 | return [code for code, quantity in stock if quantity < threshold] | Thiếu sorted; đảo ngược | [(B,1),(A,2)], ngưỡng 5 | [A,B] | [B,A] |
| v3 | if min(quantity for code, quantity in stock) >= threshold | min trên dãy rỗng; nhóm rỗng | [], ngưỡng 5 | [] | ValueError |
| v4 | 0 < quantity < threshold | Loại nhầm tồn 0; một phần tử | [(A,0)], ngưỡng 5 | [A] | [] |

v2 cần ít nhất hai mã khác nhau cùng thỏa điều kiện để quan sát sai thứ tự. v1 và v4 chỉ cần một mặt hàng; v3 cần danh sách rỗng.

## 3. Thiết kế CASES

Tất cả các dòng dùng ngưỡng 5. Kết quả mong đợi được tính bằng cách chọn số tồn nhỏ hơn 5 rồi sắp mã tăng dần.

| Dòng | Stock | Nhóm biên | Expected tính tay | Bắt bản lỗi |
|---|---|---|---|---|
| 1 | [] | Rỗng | [] | v3 |
| 2 | [(A,2)] | Một phần tử | [A] | Không |
| 3 | [(A,5)] | Một phần tử, không tồn tại | [] | v1 |
| 4 | [(B,0),(A,0)] | Có trùng, đảo ngược | [A,B] | v2, v4 |
| 5 | [(A,7),(B,7)] | Có trùng, đã xếp, không tồn tại | [] | Không |

Dòng 2 kiểm tra trường hợp bình thường; dòng 5 kiểm tra nhiều mặt hàng nhưng không có hàng dưới ngưỡng. Bảng đủ năm nhóm và bắt đủ bốn bản lỗi.

## 4. Giải thuật first_kill

- B1: Duyệt cases bằng enumerate(cases, 1).
- B2: Tách stock, threshold và expected.
- B3: Sao chép stock rồi gọi func trong try.
- B4: Nếu có ngoại lệ, trả số dòng hiện tại.
- B5: Nếu kết quả khác expected, trả số dòng hiện tại.
- B6: Nếu đúng, chuyển sang dòng tiếp theo.
- B7: Hết bảng mà không có lỗi, trả None.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{Còn dòng test?}
    B -- Không --> C[Trả None]
    B -- Có --> D[Sao chép stock và gọi func]
    D --> E{Có ngoại lệ?}
    E -- Có --> F[Trả số dòng hiện tại]
    E -- Không --> G{Kết quả khác expected?}
    G -- Có --> F
    G -- Không --> H[Chuyển dòng tiếp theo]
    H --> B
    C --> I([Kết thúc])
    F --> I
```

first_kill dừng tại lỗi đầu tiên theo đặc tả; table_report vẫn tiếp tục đánh giá các phiên bản khác độc lập. Không cần sao chép sâu vì dữ liệu stock gồm các tuple bất biến.

## 5. Kết quả chạy thực tế

```text
Bảng của đồng nghiệp:
  2 dòng, bản đúng: đạt cả
  nhóm còn thiếu: rỗng, một phần tử, có trùng, không tồn tại
  bản lỗi 1: LỌT
  bản lỗi 2: LỌT
  bản lỗi 3: LỌT
  bản lỗi 4: LỌT
Bảng của bạn:
  5 dòng, bản đúng: đạt cả
  nhóm còn thiếu: không
  bản lỗi 1: bị bắt ở dòng 3
  bản lỗi 2: bị bắt ở dòng 4
  bản lỗi 3: bị bắt ở dòng 1
  bản lỗi 4: bị bắt ở dòng 4
```

`python -m pytest -q`: 9 passed in 0.07s.
