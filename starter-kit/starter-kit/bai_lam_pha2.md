# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:** Lê Đức Anh
- **Lớp:** CNTT6
- **Link repository:** https://github.com/IT301A-LeDucAnh08082007-CNTT6/HCM_KS25_CNTT6_CTDL_GT_H01_LeDucAnh_De05
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://share.gemini.google/5aUFaQwoQdJT

## 4.6. Khách rời hàng chờ

> Chấm trực tiếp trên file glowhair/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file glowhair/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed, 1 warning in 0.01s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("KH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có KH-111, khách đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng KH-111, KH-222, KH-333; khách cuối rời hàng, sau đó thêm KH-444
   roi_hang trả True; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm KH-444: to_list() = ['KH-111', 'KH-222', 'KH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng KH-111, KH-222; gọi roi_hang("KH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng| |
| TH2. Hàng chỉ có 1 khách, khách đó rời hàng | Đúng| |
| TH3. Khách cuối rời hàng, sau đó thêm 1 khách mới | Đúng| |
| TH4. Mã khách không có trong hàng | Đúng| |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n)| Trong trường hợp xấu nhất phải duyệt tuyến tính từ đầu đến cuối hàng qua tối đa $n$ node để tìm value hoặc xác nhận không có.|
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)| Chỉ cần cập nhật vài con trỏ next, head, tail và giảm _size với số phép toán cố định không phụ thuộc $n$.|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, vẫn là $O(n)$ vì danh sách liên kết đôi chỉ giúp truy cập node đứng trước trong $O(1)$ khi đã có con trỏ tới node hiện tại, nhưng bước tìm node có giá trị value vẫn phải duyệt tuần tự tối đa $n$ phần tử.