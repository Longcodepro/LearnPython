import sys

# 1.In giá trị nhị phân, kiểu dữ liệu và thập lục phân của một 
a=10
print("Kiểu dữ liệu của a: ", type(a) )
print("Địa chỉ của a trên vùng nhớ: ", id(a))
print("Giá trị thập lục phân của a trên vùng nhớ: ", hex(id(a)))

# 2.Kiểm tra địa chỉ kiểu dữ liệu của PyObject 10
print("ob_type của 10: ", type(10))
print("Địa chỉ của ob_type của 10: ", id(type(10)))
print("Địa chỉ của kiểu int: ", id(int))

# 3.Kiểm tra số lượng tham chiếu của PyObject 10 trên HEAP
print("ob_refcount của 10: ", sys.getrefcount(10) )

# 4.Kích thước của các kiểu dữ liệu trong python
print("Kích thước của kiểu int (10): ", sys.getsizeof(10), "byte")
print("Kích thước của kiểu float (3.14): ", sys.getsizeof(3.14), "byte")
print("Kích thước của kiểu string (Hello): ", sys.getsizeof("Hello"), "byte")
print("Kích thước của kiểu list [1, 2, 3, 4]: ", sys.getsizeof([1, 2, 3, 4]), "byte")

# 5.Điều gì sẽ xảy ra nếu lưu các giá trị lớn, nhiều số hoặc nhiều chữ hơn ?
print("Kích thước của kiểu bao gồm phần header (gồm 8 byte ob_refcount và 8 byt"
"e của ob_type + 8 byte của ob_size vì tự co giãn được) + giá trị (có thể tự dãn rộng: ")
print("Ví dụ với giá trị khoảng 2 tỷ sẽ dãn ra thêm:  ", sys.getsizeof(2_000_000_000) - sys.getsizeof(10), "byte so với giá trị 10")

print("Kích thước của float có phần header cũng như int nhưng khác là không có obsize => " \
"=> kích thước để lưu giá trị là 8 byte: kích thước lưu ", sys.float_info.max)

# 5.1.Ví dụ chi tiết về float (kích thước cố định 24 bytes)
f1 = 3.14
f2 = 1e300
print("Kích thước float (3.14):", sys.getsizeof(f1), "byte")
print("Kích thước float (1e300):", sys.getsizeof(f2), "byte (không dãn rộng như int)")

max_f = sys.float_info.max
print("Vượt ngưỡng max_f * 2 sẽ thành:", max_f * 2)
print("Sai số dấu phẩy động (0.1 + 0.2):", 0.1 + 0.2)