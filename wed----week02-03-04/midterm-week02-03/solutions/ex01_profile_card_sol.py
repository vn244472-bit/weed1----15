"""
Lời giải mẫu — Bài 01
"""

ten = input("Họ tên: ").strip()
tuoi_text = input("Tuổi: ").strip()
diem_text = input("Điểm TB: ").strip()

if not ten:
    print("Tên không được để trống.")
elif not tuoi_text.isdigit():
    print("Tuổi phải là số nguyên.")
else:
    tuoi = int(tuoi_text)
    if tuoi < 0 or tuoi > 120:
        print("Tuổi không hợp lệ (0-120).")
    else:
        try:
            diem = float(diem_text)
            if diem < 0 or diem > 10:
                print("Điểm phải trong khoảng 0-10.")
            else:
                if diem >= 8.0:
                    xep_loai = "Giỏi"
                elif diem >= 6.5:
                    xep_loai = "Khá"
                elif diem >= 5.0:
                    xep_loai = "Trung bình"
                else:
                    xep_loai = "Yếu"

                print("=" * 30)
                print("     THẺ SINH VIÊN")
                print("=" * 30)
                print(f"Họ tên     : {ten}")
                print(f"Tuổi       : {tuoi}")
                print(f"Điểm TB    : {diem}")
                print(f"Xếp loại   : {xep_loai}")
                print("=" * 30)
        except ValueError:
            print("Điểm phải là số.")
