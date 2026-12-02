"""
Ví dụ nhắc lại: Guard validation + quyết định
"""

print("=== Ví dụ Guard + if/elif ===")

tuoi_text = input("Nhập tuổi: ").strip()

# Guard 1: phải là số
if not tuoi_text.isdigit():
    print("Lỗi: tuổi phải là số nguyên.")
else:
    tuoi = int(tuoi_text)

    # Guard 2: khoảng hợp lệ
    if tuoi < 0 or tuoi > 120:
        print("Lỗi: tuổi ngoài khoảng 0-120.")
    else:
        # Quyết định
        if tuoi < 13:
            print("Nhóm: Thiếu nhi")
        elif tuoi < 18:
            print("Nhóm: Thiếu niên")
        elif tuoi < 65:
            print("Nhóm: Người lớn")
        else:
            print("Nhóm: Người cao tuổi")
