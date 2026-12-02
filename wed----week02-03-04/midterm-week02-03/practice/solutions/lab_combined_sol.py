"""
Lời giải lab luyện thêm
"""

tuoi_text = input("Tuổi: ").strip()
phu_huynh = input("Có phụ huynh đi cùng? (co/khong): ").strip().lower()

if not tuoi_text.isdigit():
    print("Tuổi phải là số.")
elif phu_huynh not in ("co", "khong"):
    print("Chỉ nhận co/khong.")
else:
    tuoi = int(tuoi_text)
    if tuoi < 0 or tuoi > 120:
        print("Tuổi không hợp lệ.")
    elif tuoi >= 18:
        print("Được vào rạp.")
    elif tuoi >= 13 and phu_huynh == "co":
        print("Được vào rạp (có phụ huynh).")
    else:
        print("Không được vào rạp.")
