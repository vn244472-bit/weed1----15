"""
Lời giải mẫu — Bài 04
"""

nam_text = input("Năm sinh (1900-2025): ").strip()

if not nam_text.isdigit():
    print("Năm sinh phải là số.")
else:
    nam_sinh = int(nam_text)
    if nam_sinh < 1900 or nam_sinh > 2025:
        print("Năm sinh không hợp lệ.")
    else:
        # Kiểm tra năm nhuận
        is_leap = (nam_sinh % 4 == 0 and nam_sinh % 100 != 0) or (nam_sinh % 400 == 0)

        tuoi = 2026 - nam_sinh

        if tuoi < 13:
            nhom = "Thiếu nhi"
        elif tuoi <= 17:
            nhom = "Thiếu niên"
        elif tuoi <= 64:
            nhom = "Người lớn"
        else:
            nhom = "Người cao tuổi"

        trang_thai = "Năm nhuận" if is_leap else "Không phải năm nhuận"

        print(f"Năm sinh: {nam_sinh} ({trang_thai})")
        print(f"Tuổi hiện tại: {tuoi}")
        print(f"Nhóm tuổi: {nhom}")

        if is_leap and tuoi % 4 == 0:
            print("Bạn sinh năm nhuận và tuổi chia hết cho 4!")
