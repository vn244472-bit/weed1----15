"""
Bài 01 — Thẻ thông tin cá nhân (Week 02 + validation cơ bản)
============================================================
Mục tiêu:
- Nhận input, chuyển kiểu an toàn
- Dùng f-string
- In thẻ thông tin rõ ràng
"""

# TODO 1: Nhập tên (str), tuổi (int), điểm TB (float)
# - Dùng .strip()
# - Nếu tuổi hoặc điểm không phải số → in thông báo lỗi và dừng
# - Nếu tuổi < 0 hoặc > 120 → lỗi
# - Nếu điểm < 0 hoặc > 10 → lỗi

# TODO 2: Tính xếp loại đơn giản
# >= 8.0 → "Giỏi"
# >= 6.5 → "Khá"
# >= 5.0 → "Trung bình"
# < 5.0  → "Yếu"

# TODO 3: In thẻ theo format:
# ==============================
#      THẺ SINH VIÊN
# ==============================
# Họ tên     : Nguyễn Văn A
# Tuổi       : 20
# Điểm TB    : 8.5
# Xếp loại   : Giỏi
# ==============================

# Gợi ý:
# ten = input("Họ tên: ").strip()
# tuoi_text = input("Tuổi: ").strip()
# ...
