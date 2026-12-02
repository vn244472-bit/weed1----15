# Mini-project Giữa kỳ — Hệ thống đăng ký khóa học

## Mục tiêu tổng hợp
Kết hợp toàn bộ kỹ năng Week 02 + Week 03:
- Nhận nhiều input
- Validate chặt chẽ (guard)
- Chuyển kiểu an toàn
- Quyết định bằng if/elif/else + and/or
- In kết quả đẹp bằng f-string

## Yêu cầu chức năng

Chương trình nhận thông tin đăng ký khóa học Python và quyết định:

1. **Thông tin cần nhập**
   - Họ tên
   - Tuổi
   - Điểm kiểm tra đầu vào (0–10)
   - Có kinh nghiệm lập trình chưa? (`co` / `khong`)

2. **Validation bắt buộc**
   - Tên không được rỗng
   - Tuổi phải là số nguyên 10–60
   - Điểm phải là số thực 0–10
   - Kinh nghiệm chỉ nhận `co` hoặc `khong` (không phân biệt hoa thường)

3. **Quy tắc quyết định**
   - Nếu tuổi < 15 → **Từ chối** (quá nhỏ)
   - Nếu điểm < 4.0 → **Từ chối** (điểm quá thấp)
   - Nếu điểm >= 8.0 **và** đã có kinh nghiệm → **Nhóm Advanced**
   - Nếu điểm >= 6.5 → **Nhóm Intermediate**
   - Còn lại → **Nhóm Beginner**

4. **Output**
   In một phiếu đăng ký rõ ràng, ví dụ:

   ```
   ========================================
          PHIẾU ĐĂNG KÝ KHÓA HỌC
   ========================================
   Họ tên          : Nguyễn Văn A
   Tuổi            : 22
   Điểm đầu vào    : 7.5
   Kinh nghiệm     : Không
   --------------------------------------
   Kết quả         : ĐƯỢC NHẬN
   Nhóm học        : Intermediate
   ========================================
   ```

   hoặc khi bị từ chối:

   ```
   ...
   Kết quả         : TỪ CHỐI
   Lý do           : Điểm đầu vào quá thấp (< 4.0)
   ========================================
   ```

## Definition of done

- [ ] Tất cả input được validate trước khi tính toán
- [ ] Có case normal / boundary / invalid
- [ ] Logic if/elif rõ ràng, không nest quá sâu
- [ ] Output dùng f-string, dễ đọc
- [ ] Code sạch, tên biến `snake_case`

## Cách chạy

```bash
python mini-project/starter.py
```

Hãy tự test ít nhất các trường hợp sau:
- Tuổi 14, điểm 9, có kinh nghiệm
- Tuổi 20, điểm 3.5, không
- Tuổi 25, điểm 8.5, co
- Tuổi 19, điểm 7.0, khong
- Input chữ cái ở tuổi/điểm
"""
