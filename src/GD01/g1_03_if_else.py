# 1.If else cơ bản
score=7.0

if score>=8.5:
    print("Giỏi", end="\n")
elif score>=7.0:
    print("Khá", end="\n")
else:
    print("Trung bình")

# 2. If else có dùng các toán tử quan hệ (and, or, not)
if score<=10.0 and score>=8.5:
    print("Giỏi")
elif score<8.5 and score>=7.0:
    print("Khá")
else:
    print("Trung bình")


# 3. So sánh bắc cầu
if 8.5<= score <=10.0:
    print("Giỏi")
elif 7<=score<8.5:
    print("Khá")
else:
    print("Trung bình")

# 4. Các giá trị như False, None, 0, 0.0, "" (chuỗi rỗng), [], {}, set() sẽ được coi là false
name=input("Tên: ").strip() # dùng trip để cắt các khoảng trắng thừa
if not name: # có thể thay thế cho len(name)==0
    print("Bạn chưa có nhập tên")
else:
    print(f"Tên của bạn {name}")

# 5. Toán tử 3 ngôi'
a=5; b=6
kq="a>b" if a>b else "b>a"
print(kq)

# 6. match - case
status=404
match status:
    case 200:
        print("OK")
    case 403 | 404: # gộp nhiều giá trị
        print("Lỗi truy cập/ không tìm thấy")
    case _:
        print("Mã lỗi khác")