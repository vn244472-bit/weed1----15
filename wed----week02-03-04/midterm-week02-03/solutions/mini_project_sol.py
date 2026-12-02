"""
Lời giải mẫu — Mini-project Giữa kỳ
"""

def main():
    print("=== ĐĂNG KÝ KHÓA HỌC PYTHON ===\n")

    # 1. Tên
    ten = input("Họ tên: ").strip()
    if not ten:
        print("Tên không được để trống!")
        return

    # 2. Tuổi
    tuoi_text = input("Tuổi (10-60): ").strip()
    if not tuoi_text.isdigit():
        print("Tuổi phải là số nguyên.")
        return
    tuoi = int(tuoi_text)
    if tuoi < 10 or tuoi > 60:
        print("Tuổi phải trong khoảng 10-60.")
        return

    # 3. Điểm
    diem_text = input("Điểm kiểm tra đầu vào (0-10): ").strip()
    try:
        diem = float(diem_text)
    except ValueError:
        print("Điểm phải là số.")
        return
    if diem < 0 or diem > 10:
        print("Điểm phải trong khoảng 0-10.")
        return

    # 4. Kinh nghiệm
    kn_text = input("Có kinh nghiệm lập trình? (co/khong): ").strip().lower()
    if kn_text not in ("co", "khong"):
        print("Chỉ nhận 'co' hoặc 'khong'.")
        return
    co_kinh_nghiem = kn_text == "co"

    # 5. Quyết định
    if tuoi < 15:
        ket_qua = "TỪ CHỐI"
        ly_do = "Tuổi quá nhỏ (< 15)"
        nhom = None
    elif diem < 4.0:
        ket_qua = "TỪ CHỐI"
        ly_do = "Điểm đầu vào quá thấp (< 4.0)"
        nhom = None
    else:
        ket_qua = "ĐƯỢC NHẬN"
        ly_do = None
        if diem >= 8.0 and co_kinh_nghiem:
            nhom = "Advanced"
        elif diem >= 6.5:
            nhom = "Intermediate"
        else:
            nhom = "Beginner"

    # 6. In phiếu
    print()
    print("=" * 40)
    print("       PHIẾU ĐĂNG KÝ KHÓA HỌC")
    print("=" * 40)
    print(f"Họ tên          : {ten}")
    print(f"Tuổi            : {tuoi}")
    print(f"Điểm đầu vào    : {diem}")
    print(f"Kinh nghiệm     : {'Có' if co_kinh_nghiem else 'Không'}")
    print("-" * 40)
    print(f"Kết quả         : {ket_qua}")
    if nhom:
        print(f"Nhóm học        : {nhom}")
    if ly_do:
        print(f"Lý do           : {ly_do}")
    print("=" * 40)


if __name__ == "__main__":
    main()
