"""
Bài 04 — Năm nhuận + Tính tuổi (logic điều kiện phức tạp hơn)
==============================================================
Mục tiêu:
- Viết điều kiện năm nhuận đúng
- Kết hợp nhiều bước xử lý
"""

# TODO 1: Nhập năm sinh (int, 1900–2025)
# Validate năm hợp lệ

# TODO 2: Kiểm tra năm sinh có phải năm nhuận không
# Quy tắc:
# - Chia hết cho 4
# - NHƯNG không chia hết cho 100
# - TRỪ KHI chia hết cho 400
# (2000 → nhuận, 1900 → không, 2024 → nhuận, 2100 → không)

# TODO 3: Tính tuổi hiện tại (giả sử năm hiện tại là 2026)
# tuoi = 2026 - nam_sinh

# TODO 4: In thông tin
# Năm sinh: 2000 (Năm nhuận)
# Tuổi hiện tại: 26
# Nhóm tuổi: Người lớn   ← dùng lại logic phân nhóm tuổi từ Week 03

# Bonus (thử thách):
# Nếu năm sinh là năm nhuận và tuổi chia hết cho 4 → in thêm
# "Bạn sinh năm nhuận và tuổi chia hết cho 4!"
