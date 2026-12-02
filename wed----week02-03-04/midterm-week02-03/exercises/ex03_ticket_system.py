"""
Bài 03 — Hệ thống bán vé (Guard + if/elif + boolean)
====================================================
Mục tiêu:
- Guard validation thật chặt
- Kết hợp điều kiện tuổi + loại vé
"""

# TODO 1: Nhập
# - tên (không được rỗng)
# - tuổi (0–120)
# - loại vé: "thuong" | "vip" | "sinh_vien"  (chấp nhận cả chữ hoa/thường)

# TODO 2: Quy tắc giá vé
# Tuổi < 6          → Miễn phí (mọi loại)
# Tuổi 6–17
#   - thuong      → 40_000
#   - vip         → 70_000
#   - sinh_vien   → 35_000
# Tuổi 18–59
#   - thuong      → 80_000
#   - vip         → 150_000
#   - sinh_vien   → 60_000
# Tuổi >= 60
#   - thuong      → 50_000
#   - vip         → 90_000
#   - sinh_vien   → 45_000

# TODO 3: Nếu loại vé không hợp lệ → từ chối
# TODO 4: In kết quả dạng:
# Xin chào An!
# Tuổi: 22 | Loại vé: sinh_vien
# Giá vé: 60,000 VND
