# ĐẾM TỪ
"""
Đề: Nhập một chuỗi s bất kỳ có thể chứa nhiều khoảng trắng thừa ở đầu, cuối và giữa các từ 
(vd: "   hoc   python   rat  vui   "). Hãy đếm số từ trong chuỗi (Output: 4).

Ràng buộc: Cấm dùng .split(), .strip(), len(). Chỉ dùng vòng lặp for duyệt từng ký tự và biến cờ trạng thái.
"""
s=input("Nhập vào chuỗi s: ")
count=0
flag=False
for i in s:
    print(f"Checking {i}...")
    if i!=" ":
        flag=True
    elif flag:
        flag=False
        count+=1
    print(f"{count=}")

if flag:
    count+=1

print(f"String {s} having {count} word")