# 1. For trong Python là for each
for item in "Hello":
    print(item, end="")

# 2. Chạy theo chỉ số i
print("\n")
for i in range(5):
    print(i, end=" ")

print("\n")
for i in range(2, 6):
    print(i, end=" ")

print("\n")
for i in range(10, 2, -2):
    print(i, end=" ") 

# 3. Dùng enumerate
print("\n")
for index, value in enumerate("ABC"):
    print(f"index = {index}, value = {value}")

# 4. While
while True:
    n=int(input("Nhập số dương lần 1: "))
    if n>0:
        break

# Có thể dùng thêm else để có cuối for, while vì không bị ảnh hưởng bởi break
error=2; c=0
while 0<=c<=2:
    n=int(input("Nhập số dương lần 2: "))
    c+=1
    if n>0:
        print("Đã nhập đúng số dương !")
        break
else:
    print("Quá trình nhập số kết thúc")