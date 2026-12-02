"""
Lời giải mẫu — Bài 02
"""

diem_text = input("Nhập điểm (0-10): ").strip()
tin_chi_text = input("Số tín chỉ (1-30): ").strip()

try:
    diem = float(diem_text)
    tin_chi = int(tin_chi_text)
except ValueError:
    print("Điểm hoặc số tín chỉ không hợp lệ.")
else:
    if not (0 <= diem <= 10):
        print("Điểm phải trong 0-10.")
    elif not (1 <= tin_chi <= 30):
        print("Số tín chỉ phải trong 1-30.")
    else:
        if diem >= 9.0:
            xep_loai = "Xuất sắc"
        elif diem >= 8.0:
            xep_loai = "Giỏi"
        elif diem >= 6.5:
            xep_loai = "Khá"
        elif diem >= 5.0:
            xep_loai = "Trung bình"
        else:
            xep_loai = "Yếu"

        hoc_phi = tin_chi * 500_000

        if xep_loai in ("Xuất sắc", "Giỏi"):
            hoc_phi = int(hoc_phi * 0.8)
        elif xep_loai == "Yếu":
            hoc_phi = int(hoc_phi * 1.1)

        print(f"Điểm: {diem} | Xếp loại: {xep_loai}")
        print(f"Số tín chỉ: {tin_chi}")
        print(f"Học phí phải đóng: {hoc_phi:,} VND")
