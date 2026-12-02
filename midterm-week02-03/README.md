# Giữa kỳ — Tuần 02 + Tuần 03
## Biến · Kiểu dữ liệu · Input/Output + Câu lệnh điều kiện · Boolean · Validation

> **Python Journey** — Đề kiểm tra giữa kỳ kết hợp nội dung Week 02 và Week 03  
> Thời gian gợi ý: 90–120 phút  
> Phạm vi: Variables, Types, `input()`, type conversion, f-string + `if/elif/else`, `and/or/not`, guard validation

---

## Mục tiêu kiểm tra

Sinh viên cần thể hiện được:

**Từ Week 02**
- Khai báo và sử dụng biến đúng `snake_case`
- Phân biệt `int`, `float`, `str`, `bool`
- `input()` luôn trả về `str` → phải chuyển kiểu có chủ đích
- Dùng f-string để tạo output rõ ràng
- Xử lý input không hợp lệ (text không phải số)

**Từ Week 03**
- Viết `if / elif / else` đúng thứ tự ưu tiên
- Kết hợp điều kiện với `and`, `or`, `not`
- Guard-style validation (kiểm tra sớm, return sớm)
- Tránh nested sâu không cần thiết

---

## Cấu trúc đề

```text
midterm-week02-03/
├── README.md                 ← file này
├── notes-summary.md          ← tóm tắt kiến thức cần nhớ
├── exercises/                ← 4 bài tập chính (bắt buộc)
│   ├── ex01_profile_card.py
│   ├── ex02_grade_and_fee.py
│   ├── ex03_ticket_system.py
│   └── ex04_leap_and_age.py
├── mini-project/             ← bài tổng hợp (quan trọng)
│   ├── README.md
│   └── starter.py
├── practice/                 ← bài luyện thêm (tùy chọn)
│   ├── starter/
│   └── solutions/
├── solutions/                ← lời giải tham khảo (chỉ mở sau khi làm xong)
└── examples/                 ← vài ví dụ nhắc lại
```

---

## Hướng dẫn làm bài

1. Đọc `notes-summary.md` để ôn nhanh.
2. Làm lần lượt 4 bài trong `exercises/`.
3. Hoàn thành `mini-project/starter.py` (đây là phần quan trọng nhất).
4. Chỉ mở `solutions/` sau khi đã tự làm và kiểm tra.
5. Thử các trường hợp:
   - Input hợp lệ (normal)
   - Input biên (boundary)
   - Input sai / rỗng / chữ (invalid)

---

## Tiêu chí đánh giá gợi ý (thang 10)

| Phần              | Điểm | Nội dung chính                                      |
|-------------------|------|-----------------------------------------------------|
| Exercises (4 bài) | 5.0  | Đúng logic, đúng kiểu dữ liệu, có validation cơ bản |
| Mini-project      | 4.0  | Guard validation + if/elif rõ + f-string đẹp        |
| Code style        | 1.0  | Tên biến `snake_case`, code sạch, comment hợp lý    |

**Lưu ý:** Đây là đề tự luyện / đề giữa kỳ mẫu. Điểm chính thức do giảng viên quyết định.

---

## Lệnh chạy nhanh

```bash
# Từ thư mục midterm-week02-03
python exercises/ex01_profile_card.py
python exercises/ex02_grade_and_fee.py
python exercises/ex03_ticket_system.py
python exercises/ex04_leap_and_age.py
python mini-project/starter.py
```

Chúc bạn làm bài tốt! 🐍
