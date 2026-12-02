# Tóm tắt kiến thức Giữa kỳ (Week 02 + Week 03)

## 1. Biến & Kiểu dữ liệu (Week 02)

```python
# 4 kiểu cơ bản
ten = "An"          # str
tuoi = 20           # int
diem = 8.5          # float
dang_hoc = True     # bool

print(type(ten))    # <class 'str'>
```

### Quy tắc đặt tên
- `snake_case`: `diem_trung_binh`, `nam_sinh`
- Không bắt đầu bằng số, không dùng từ khóa (`if`, `for`, `class`...)

### input() luôn trả về str
```python
tuoi_text = input("Nhập tuổi: ")   # luôn là str
tuoi = int(tuoi_text)              # phải chuyển kiểu
```

### Chuyển kiểu có chủ đích
```python
int("25")      # 25
float("3.14")  # 3.14
str(100)       # "100"
bool(0)        # False
bool("")       # False
bool("False")  # True  ← cẩn thận!
```

### f-string
```python
print(f"Xin chào {ten}, bạn {tuoi} tuổi.")
print(f"Điểm: {diem:.1f}")
```

---

## 2. Câu lệnh điều kiện (Week 03)

### Cú pháp chuẩn
```python
if dieu_kien_1:
    # khối 1
elif dieu_kien_2:
    # khối 2
else:
    # khối còn lại
```

### Thứ tự ưu tiên rất quan trọng
```python
# Đúng: kiểm tra từ cao xuống thấp
if diem >= 9:
    xep_loai = "Xuất sắc"
elif diem >= 8:
    xep_loai = "Giỏi"
elif diem >= 6.5:
    xep_loai = "Khá"
# ...
```

### Toán tử logic
```python
and   # cả hai đúng
or    # ít nhất một đúng
not   # đảo ngược
```

### Guard validation (kiểm tra sớm)
```python
tuoi_text = input("Tuổi: ").strip()

if not tuoi_text.isdigit():
    print("Tuổi phải là số nguyên dương")
else:
    tuoi = int(tuoi_text)
    if tuoi < 0 or tuoi > 120:
        print("Tuổi không hợp lệ")
    else:
        # xử lý bình thường
        ...
```

### Truthy / Falsy nhanh
- Falsy: `0`, `0.0`, `""`, `None`, `False`, `[]`, `{}`
- Còn lại hầu hết là Truthy

---

## Mẹo làm bài giữa kỳ

1. Luôn `.strip()` input trước khi xử lý.
2. Kiểm tra rỗng / không phải số **trước** khi `int()` / `float()`.
3. Viết `if/elif` từ điều kiện chặt → lỏng.
4. Dùng early return / early print để tránh nest sâu.
5. Test 3 nhóm case: normal – boundary – invalid.
