"""
Lời giải mẫu — Bài 03
"""

ten = input("Tên: ").strip()
tuoi_text = input("Tuổi: ").strip()
loai_ve = input("Loại vé (thuong/vip/sinh_vien): ").strip().lower()

if not ten:
    print("Tên không được rỗng.")
elif not tuoi_text.isdigit():
    print("Tuổi phải là số.")
else:
    tuoi = int(tuoi_text)
    if tuoi < 0 or tuoi > 120:
        print("Tuổi không hợp lệ.")
    elif loai_ve not in ("thuong", "vip", "sinh_vien"):
        print("Loại vé không hợp lệ.")
    else:
        if tuoi < 6:
            gia = 0
        elif tuoi <= 17:
            gia = {"thuong": 40000, "vip": 70000, "sinh_vien": 35000}[loai_ve]
        elif tuoi <= 59:
            gia = {"thuong": 80000, "vip": 150000, "sinh_vien": 60000}[loai_ve]
        else:
            gia = {"thuong": 50000, "vip": 90000, "sinh_vien": 45000}[loai_ve]

        print(f"Xin chào {ten}!")
        print(f"Tuổi: {tuoi} | Loại vé: {loai_ve}")
        print(f"Giá vé: {gia:,} VND")
