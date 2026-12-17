# 1.Xuất
# 1.1.Dùng sep và end
print(10, 20, 30, sep="-", end=".\n")
# 1.2.Dùng f-string
name="Long"; a=10; b=20
print(f"Tên của tôi là: {name}")
print(f"Tổng a và b là: {a+b}")
# Các định dạng hay dùng
# 1.3.Dạng làm tròn số thập phân
print(f"Kết qủa của 10/3 là: {10/3:.2f}")
# 1.4.Dạng ngăn cách hàng nghìn
print(f"Tiền: {1500000:,}")
# 1.5.Dạng đổi sang dạng nhị phần :b hoặc thập lục phân :x
print(f"Nhị phân của 10 là: {10:b}")
print(f"Thập lục phân của 10 là: {10:x}")
# 1.6.Đùng để debug, in cả tên biến lẫn giá trị
a=5
print(f"{a=}")

# 2.Nhập
# 2.1.Kiểu dữ liệu khi nhập luôn là kiểu string
name=input("Tên của bạn là gì ?: ")
print(f"Kiểu dữ liệu của biến name khi nhập tên xong là {type(name)}")
# 2.2.Khi muốn nhập số phải ép sang kiểu int hoặc float 
a=int(input("Giá trị của a: "))
b=float(input("Giá trị của b: "))
print(f"Kiểu dữ liệu của a là {type(a)} và b là {type(b)}")
# 2.3.Dùng map và split để nhập nhiều biến
a, b=map(int, input("Nhập a và b: ").split())
print(f"a({type(a)}) = {a}, b({type(b)}) = {b}")    