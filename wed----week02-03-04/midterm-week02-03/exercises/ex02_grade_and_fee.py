"""
Bài 02 — Xếp loại + Tính học phí (if/elif + and/or)
===================================================
Mục tiêu:
- Kết hợp nhiều điều kiện
- Dùng and / or
- Tính toán sau khi validate
"""

# TODO 1: Nhập điểm (0-10) và số tín chỉ (1-30)
# Validate cả hai phải là số hợp lệ trong khoảng

# TODO 2: Xếp loại học lực
# >= 9.0          → Xuất sắc
# 8.0 – 8.9       → Giỏi
# 6.5 – 7.9       → Khá
# 5.0 – 6.4       → Trung bình
# < 5.0           → Yếu

# TODO 3: Tính học phí
# - Học phí cơ bản = số_tín_chỉ * 500_000
# - Nếu xếp loại "Xuất sắc" hoặc "Giỏi" → giảm 20%
# - Nếu xếp loại "Yếu" → phụ thu 10%
# - Các trường hợp còn lại → không giảm/không phụ thu

# TODO 4: In kết quả rõ ràng bằng f-string
# Ví dụ:
# Điểm: 8.7 | Xếp loại: Giỏi
# Số tín chỉ: 18
# Học phí phải đóng: 7,200,000 VND
